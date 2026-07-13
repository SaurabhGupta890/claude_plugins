# Portfolio Rebalancer — Cross-Border Concentration & Tax Intelligence

A plugin for an **India Resident & Ordinarily Resident (ROR)** who is a **Non-Resident Alien (NRA)
for US tax**, holding a large single-stock position from past MNC employment (Amazon, Microsoft,
Google, Meta) — RSUs/ESPP that quietly compounded into 30–40% of net worth.

It runs **one journey with two connected halves**:

1. **Diagnosis** — how concentrated are you, and is the risk worth it?
2. **Execution** — given India LTCG at ~15% and **$0 US tax as an NRA**, when, how much, and
   from which account do you sell?

These are not separate flows. The concentration diagnosis drives the sell decision; the
tax reconciliation decides the timing and sequencing. The plugin never presents them as two
entry points.

## What it produces

| # | Deliverable | Format |
|---|---|---|
| 1 | **Consequence map** — "is my stock worth the risk?" | Inline chart + Word doc |
| 2 | **Goal bucket plan** — Survival / Goal / Endowment | Markdown |
| 3 | **Rebalancing plan** — policy portfolio, price ladder, tax ledger | Markdown |
| 4 | **Execution ledger** — the core deliverable, a time-ordered trade trail | Markdown |
| 5 | **New investments tracker** — tranche plans for reinvestment | Markdown |
| 6 | **Live dashboard** — concentration + ledger status | Cowork artifact (HTML) |
| 7 | **Weekly monitoring** — 6-check plan-integrity scan | Scheduled task |

## Three gates

The journey stops for explicit confirmation at three points:
**Consequence map → Goal buckets → Ledger sign-off.** Nothing proceeds without a yes.

## Design principles

- **Value before account linking.** Two data paths, the person's choice up front: quick manual
  inputs for a rough map, or document upload (CAS / AIS / broker statement) for a precise one — no
  Gmail scan, no brokerage login, no account connection.
- **Explain the *why*.** Every recommendation cites a framework principle so the user
  understands the logic, not just the checklist.
- **Decision-support, not tax advice.** Every tax output ends with "confirm effective rates
  with your cross-border CA before executing."
- **Scope: ROR + NRA only (v1).** RNOR-transition and dual-residency treaty cases are flagged
  and handed off to a cross-border CA — they change the math too much to automate safely.

## Requirements

See `CONNECTORS.md`. In short: built-in WebFetch/WebSearch (prices + risk stats), Computer Use (moving
downloaded files), Cowork artifact tools (dashboard), and Scheduled tasks (weekly scan). The
skill degrades gracefully when any are missing.

## Not a recommendation engine

Nothing this plugin produces is a recommendation to buy or sell a specific security. It is a
framework for matching a portfolio to the risk the user actually chose, and a tax-timing
calculator that surfaces choices. All trades, filings, and account actions are executed by the
user.
