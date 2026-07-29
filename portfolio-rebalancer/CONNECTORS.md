# Connectors

This plugin is designed to deliver value **before any account linking**. The core journey
(Phases 1–6) runs entirely on documents the user uploads — a CAS statement, an AIS PDF, a
broker positions export. No Gmail scan, no brokerage login, no account connection is required
to produce the consequence map, goal buckets, rebalancing plan, or execution ledger.

The connectors below add the *live* layer — the persistent dashboard and the weekly monitoring
job. Each degrades gracefully: if it's missing, the skill still completes the journey and tells
the user what the missing piece would have added.

## Connectors used

| Connector | What it does | Required for | Setup |
|-----------|-------------|--------------|-------|
| **WebFetch / WebSearch** (built-in) | Looks up current prices and each name's published risk stats (worst drawdown, volatility) for the Phase 3 table and the weekly monitoring scan. No API key, no account linking. | Phase 3 table, Phase 7 monitoring | Built in — nothing to set up |
| **Computer Use** | Moves broker/CAS/AIS files the user downloads from `~/Downloads` into the workspace so the skill can read them. | Convenience during Phase 2 | Approve the app when prompted |
| **Cowork artifact tools** | Saves the persistent HTML dashboard (`create_artifact` / `update_artifact`). | Phase 7 dashboard | Built into Cowork |
| **Scheduled tasks** | Registers the weekly plan-integrity scan (`create_scheduled_task`). | Phase 7 monitoring | Built into Cowork |

## Connectors this plugin deliberately does NOT use

**Brokerage and market-data connectors (IBKR, or any other) are out of scope — never called, not
even read-only.** Even if one is connected in the user's session, this plugin must not use it for
quotes, positions, balances, or sector/theme lookups. Three reasons:

- Those connectors authenticate against a **real funded account**; most users of this plugin won't
  have one, so any path built on it is untested for them.
- Their tool surface includes **order placement** — that should not be within this plugin's reach
  at all, given it advises on selling concentrated positions.
- The journey is designed to work from **uploaded documents + WebFetch/WebSearch**, so nothing is
  gained by linking an account.

If live prices are needed, use WebFetch/WebSearch (below). FX month-end rates come from the
bundled dataset via `scripts/fx_lookup.py`.

## Prices and market stats (WebFetch / WebSearch — no bundled feed)

There is **no bundled price-fetching script**. Earlier versions shipped a Stooq client; it was
removed because a script hitting a single vendor is unreliable and cuts against the environment's
sanctioned-fetch rules. Instead, the skill uses the built-in **WebFetch / WebSearch** tools to look
up: (a) current prices, and (b) each holding's published **worst peak-to-trough drawdown** and
**annualised volatility**. The bundled `scripts/portfolio_metrics.py` then turns those numbers —
plus the vest lots and current price — into the risk-adjusted table (XIRR, Sharpe, worst-case loss).

The Phase 3 "one bad year" chart needs almost nothing: the value the person already holds, plus two
drawdown figures. So even with no live data it still renders from the user's own number and a couple
of well-known stats. If a holding can't be priced (many Indian REITs/InvITs/MFs), the monitoring
scan flags it "update manually" and continues — it never blocks on one failed lookup. Per Cowork
rules, do not fall back to `curl`/`wget`/`requests` to route around a blocked fetch.

## Computer Use

Used only to move already-downloaded files (broker export, CAS, AIS) from `~/Downloads` into
the workspace folder so the Read tool can open them. This is a convenience — the user can also
drag files straight into the chat.

## Cowork artifact tools

`create_artifact` saves the Phase 7 dashboard as a self-contained HTML page that persists
across sessions and renders from the **last saved ledger values**, with their as-of date shown.
It is deliberately **not** wired to a market/price connector — no `mcp_tools`, no `callMcpTool`
for quotes. Price refreshes happen in the weekly monitoring job via WebFetch/WebSearch.
`update_artifact` refreshes it when the ledger changes.

## Scheduled tasks

`create_scheduled_task` registers the weekly monitoring scan (default: Monday 8am). The job
reads the saved ledger, fetches current prices, runs the six checks (see SKILL.md Phase 7), and
messages the user. It never links an account or reads email.

## What happens without each connector

| Connector missing | Fallback behaviour |
|-------------------|-------------------|
| WebFetch/WebSearch unavailable | Phase 3 chart still renders from the user's own value + known drawdown stats; risk-adjusted table asks the user for the missing figures; monitoring scan flags "prices unavailable this run" and still checks calendar triggers, overdue items, and holding-period milestones from dates in the ledger |
| Computer Use | Skill asks the user to drag the downloaded file into chat instead |
| Cowork artifact tools | Skill delivers the dashboard as a standalone HTML file in the workspace instead of a live artifact |
| Scheduled tasks | Skill writes the six-check routine into the ledger as a manual monthly checklist and offers to re-run it on request |
