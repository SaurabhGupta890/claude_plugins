# Backlog — portfolio-rebalancer

Recorded for later; **not** part of current shipped behaviour. Today the plugin is a decision-support
**primer** that motivates rebalancing with rough numbers and hands exact execution to the user's CA.
These two items turn the rough primer into an exact-liability tool once there's demand.

---

## A. Per-vest-date SBI TT exchange rates (filing-grade FX)

**Today:** every script takes a single `fx` input (illustrative ~94.6) and outputs are labelled
approximate. Fine for the rough map; wrong for filing.

**Correct references:**
- Rough current USD/INR → the **RBI reference rate**, published daily by **FBIL** (RBI displays it).
- Filing figures → the **SBI TT (telegraphic transfer) buying rate on the relevant date**: the
  vest-date TTBR sets each lot's rupee **cost basis**; the sale-date TTBR converts proceeds. Per-lot,
  per-date — not one blended rate. The CA applies these.

**Plan:**
- Add an MCP tool that returns the SBI TTBR for a given date (date → rate).
- Let `lot_optimizer.py` and `portfolio_metrics.py` accept a **per-lot `fx`** (vest-date rate) instead
  of one global `fx`, so lot-level gains are filing-accurate when vest dates are known.
- Add a line to every tax output: "rough figures use one current USD/INR; actual basis/proceeds use
  the SBI TTBR per lot date — confirm with your CA."

## B. crossledger.in MCP sync → exact liabilities

**Plan:**
- Ship a `.mcp.json` at the plugin root pointing at a crossledger MCP server (handles POST/auth — the
  sanctioned network path; WebFetch is GET-only, a bundled fetch script hits the bash-sandbox wall).
- Sync the saved ledger + lot data to the server; server computes exact liabilities (using per-date
  TT rates, surcharge tiers, PAN split) and returns them; plugin shows a **rough → exact diff** on the
  existing ledger and updates the dashboard in place (`update_artifact`).

**Trust / regulatory (do before shipping this):**
- The MCP server registers on update and the user is **prompted to approve/trust it** — not silent.
- Sending users' financial PII off-device needs explicit consent and real data-handling.
- "Exact liabilities / advice" can cross into regulated territory in India (SEBI RIA / tax-practitioner
  rules). Position as "compute + hand to your CA," and get a professional review before this phase.

## Rollout notes (applies to both)

- Bump `plugin.json` `version`; users pull via `/plugin marketplace update`. Keep the version line
  monotonic (next is > 1.8.x).
- A new MCP server / new domain triggers a **re-consent prompt** on update — expect some installed
  users to opt in explicitly rather than auto-flow.
- Persisted **ledger (workspace .md), dashboard (artifact), and profile (memory)** survive updates —
  the incremental journey builds on them via Phase 0 resume, it doesn't restart.
- Need an **interest signal**: the "personalized version includes…" CTA is the hook — keep a clear
  "want the exact TT-rate/sync version? reach me here" so demand is observable before building B.
