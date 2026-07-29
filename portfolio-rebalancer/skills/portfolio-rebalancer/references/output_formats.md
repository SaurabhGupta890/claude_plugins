# Output Formats — field-by-field specs for all five deliverables

Build each deliverable to the structure below. These are structural templates, not content to
copy — replace every figure with the person's actual numbers. Match the reference documents'
tone: direct, specific numbers over ranges, tables for holdings/phases/tax, callout boxes for
compliance warnings, one-line checklist items, disclaimers only as end-footnotes.

**No bare "§N" citations in any deliverable.** These files use §N as internal shorthand; the
documents the person receives must not. Wherever a principle is cited, write the plain-language
reason in parentheses instead (see the mapping in SKILL.md → "prime directive"). A reader or their
CA should never see a dangling reference.

Contents:
1. Consequence Map (chart + .docx) — Phase 3
2. Goal Bucket Plan (.md) — Phase 4
3. Rebalancing Plan (.md) — Phase 5
4. Execution Ledger (.md) — Phase 6
5. New Investments Tracker (.md) — Phase 6
6. Dashboard & Monitoring (HTML artifact + scheduled task) — Phase 7

---

## 1. Consequence Map — Phase 3

### 1A. Chart — the "one bad year" chart (inline SVG via `show_widget`)

**One** chart, rendered inline in chat from `assets/consequence_chart_template.svg` — not a
matplotlib image, not a sidebar file. Two horizontal bars on the **same base = the value the person
holds today**, showing how much one bad year takes from each:
- **Keep-all bar** — today's value; red "loses" chunk = concentrated names' combined worst
  peak-to-trough drawdown (web-fetched) × today's value.
- **Diversified bar** — the *same* today's value; a much smaller red chunk = the broad core's worst
  drawdown (typically ~15–20%) × today's value.

Both losses on the **same base**, so the comparison is fair. The big loss number (e.g. "−₹2.20 Cr"
vs "−₹0.80 Cr") is the biggest text. Footer: "Diversifying does not change today's value — it
changes how much one bad year can take away."

**Forward risk only — never a backward value race.** Do not rewind to a past equal start; for a
position concentrated *because it won*, that always argues for holding and defeats the tool. The
"did the bet pay off?" question lives in the risk-adjusted table (§3 below), not here.

Fill the template tokens (see the SVG's own header comment for the list + the bar-width formula):
```
keeps        = today_value − loss
loss         = today_value × worst_drawdown%
kept_bar_px  = round( (keeps / today_value) × 756 )
lose_bar_px  = 756 − kept_bar_px
```
After the doc is built, **re-render this chart inline alongside the delivered document** at Gate 1.

### 1B. Consequence map document (.docx) — use the `docx` skill

Header block: title "Is your [STOCK] worth the risk?", subtitle, a date/price/FX line, and a
lakh/crore legend line. **Fidelity banner:** if the map was built from rough inputs (Path A), add
a visible line — "Estimated — built from approximate inputs; upload your statements to make it
exact" — and mark estimated figures (basis, concentration, tax) as approximate. Drop the banner
once the map is hardened from uploaded documents. When hardening, open with a short **"what
changed"** note (concentration %, basis, exit tax — *estimated → actual*) before the sections.
Then six sections (mirror the AMZN sample exactly):

**Section 1 — "The one number that matters"** (shaded callout box, full width). Two figures in
plain language: (a) tax to exit today (one-time) vs (b) rupee loss if the stock repeats its worst
crash. One-sentence frame: *paying the tax is cheaper than one bad year.* (§6)

**Section 2 — The position** (Heading 1). Intro line noting how many vest events and whether all
lots are >24 months (LTCG). Then a table:

| Vest date | Shares | Price (USD) | Your tax cost in ₹ | Worth today (₹) | Profit (₹) |
|---|---|---|---|---|---|
| … one row per lot … | | | | | |
| **TOTAL** | Σ | | Σ | Σ | Σ |

"Tax cost" column = the India LTCG that lot would trigger if sold today. Compute it the Rule 115
way — basis = vest price × **SBI TTBR of the month-end preceding that lot's vest**, proceeds =
current price × **TTBR of the month-end preceding the sale** — so rupee depreciation is inside
the gain (see `tax_rates.md` → "FX for the tax computation"). State the rates used and their
month-end dates in the assumptions footnote. Add a concentration line: "[STOCK] = X% of total investable savings; most planners cap
any single stock at 10%." No lot data → single approximate row from average basis, labelled.

**Section 3 — Did holding pay off? (risk-adjusted)** (Heading 1). Intro on XIRR + a one-line
Sharpe explainer (>0.5 well rewarded, <0.2 lots of risk for little). **Populate this table from
`scripts/portfolio_metrics.py`** (XIRR from vest dates, Sharpe, volatility, max drawdown,
worst-case rupee loss) — do not hand-compute the numbers. Table — user's stock vs 3 peers over the
same period:

| [vest period] | STOCK | PEER1 | PEER2 | PEER3 |
|---|---|---|---|---|
| Return (XIRR from vest dates) | | | | |
| Worst single drop (peak→trough) | | | | |
| Sharpe ratio (higher = better) | | | | |
| Annualised volatility | | | | |
| On a ₹X position: worst-case loss | | | | |

Then a **Verdict** callout: name which stock had the best risk-adjusted return and whether the
concentrated bet paid for its risk (§1, §7).

**Section 4 — Your four options** (Heading 1). Preface callout ("the big picture": holding is a
legitimate call for a believer with a long horizon; these numbers make it a conscious choice).
State the FY, position value, and tax basis assumed. Then the options table:

| Option | Shares sold | You receive (gross) | Tax owed | You keep (net) | STOCK still in portfolio |
|---|---|---|---|---|---|
| A — Hold everything | None | — | ₹0 today | — | X% of savings |
| B — Sell everything this year | all | ₹… | ₹… | ₹… | 0% |
| C — Sell in 2–3 annual batches | …/yr | ₹…/yr | ₹…/yr (₹… total) | ₹… | X%→0% over N yrs |
| D — Reduce to ~8–10% cap | … | ₹… | ₹… | ₹… reinvest + ₹… kept | ~8–10% |

Under each option add a "What this means" line (1–2 sentences, honest tradeoff). Close with a
**Bottom line** callout: the tax spread across all four options is at most ₹X — far smaller than
the risk carried (state a concrete crash-loss for contrast). (§6)

**Section 5 — After you sell: where does the money go?** (Heading 1). Compare do-nothing vs
Option-D diversified:

| | If you do nothing | Option D: STOCK kept | Option D: proceeds reinvested | Option D: combined |
|---|---|---|---|---|
| STOCK | ₹… | ₹… | — | ₹… |
| S&P 500 (35%) | — | — | ₹… | ₹… |
| Nifty 50 (25%) | — | — | ₹… | ₹… |
| Gold / SGB (20%) | — | — | ₹… | ₹… |
| US short bonds (20%) | — | — | ₹… | ₹… |
| **Total** | ₹… | ₹… | ₹… | ₹… |
| STOCK as % of savings | X% | ~8% | — | ~8% |
| Worst historical drop | −…% | −…% | ~−15% | ~−20% |
| **If [crash year] repeats: loss** | −₹… | −₹… | −₹… | **−₹…** |

**Section 6 — "Your personalized version includes"** (shaded CTA box). Bullet list of what the
full plan adds: actual vest-date/price lot-level tax; exact FY26-27 vs cross-FY split; Schedule FA
check on all US accounts; whether residency history changes what India can tax; US estate-tax
exposure (the $60k vs $13M gap); before/after using actual India MF/FD; a review call. Keep this
box in the full report too — it becomes the summary of what the execution plan delivers.

**Assumptions footnotes** (list, at the very end): prices/FX and date; India tax basis (§112,
12.5%, surcharge tiers, 4% cess, "verify with a CA"); risk-metric window + risk-free rate;
diversified allocation; "information only, not investment or tax advice"; note any figures marked
approximate.

---

## 2. Goal Bucket Plan (.md) — Phase 4

Title + a corpus-basis line (investable total, monthly/annual spend, age, horizon, and which
liabilities are salary-funded vs corpus-funded). Then:

- **"One corpus → buckets" table:** Bucket | Job | Horizon | Risk posture. **Two or three buckets,
  not always three** — the goal bucket only exists if the person named a dated near-term goal.
- **Bucket 1 — Survival (₹…):** sized so the annual spend is safe at ~3% withdrawal. Its defensive
  mix applies to the money drawn *soon*; if salary covers spending for years, keep it growth-tilted
  early and glide toward its defensive split as withdrawals approach — don't hard-code a static
  60/40 from day one. State the won-the-game test (withdrawal rate vs 2–3%). **State the inflation
  basis explicitly:** the withdrawal rate is held constant in **real** terms and the equity portion
  carries the inflation growth — that's why Survival isn't all bonds. If you quote "₹X/yr forever,"
  note it's today's rupees held real.
- **Bucket 2 — Goal-specific (₹…, INR, de-risked) — INCLUDE ONLY IF a dated goal is due within ~5
  years.** Whatever goal *they* named (home, vehicle, education, business, property — never assume
  one). A dated rupee liability inside 5 years: ~85–100% Indian stability now, glide to 100% liquid
  12–18 months before the date; include a **sizing table** of 2–3 budget scenarios showing the
  Endowment remainder and that Survival stays intact. **A goal 10+ years out does NOT get this
  bucket** — it stays in the growth core. **No near-term goal → omit this bucket entirely** and that
  money stays in Endowment.
- **Bucket 3 — Endowment (₹…):** the surplus; ~85–90% global equity; note any capped
  speculative/multi-bagger sleeve carved from here (never from Survival or the Goal bucket).
- **"How it nets out"** paragraph: carving a *near-term* goal bucket + a right-sized Survival floor
  refines the policy mix — but only near-term needs pull equity down. With no near-term goal and
  income covering spending, equity stays high; don't let the buckets manufacture stability the
  horizon doesn't require.
- **Real-world flags** — only when relevant to the goal the person actually named (e.g. for real
  estate/land: title/encumbrance/zoning due diligence, any state-specific land-purchase eligibility
  or ceiling rules, timeline realism). Omit if there's no such goal.
- **Action items:** one-line checkboxes.
- End-footnote disclaimer.

Sizing logic: each bucket = the **smallest** of capacity / need / tolerance (§2). Equity % from
**max tolerable drawdown × 2**. If the portfolio is the sole income source, say capacity is lower
than it looks and shade more conservative. **Size the cash/liquidity reserve from the actual
income situation, not a generic "6× expenses":** a salary-covered, no-debt household needs a far
leaner reserve than a portfolio-is-the-runway one — and check whether existing safe assets
(SGOV/FD/debt) already cover it before parking *new* money there. Over-parking cash in a
growth-oriented plan is a real cost.

---

## 3. Rebalancing Plan (.md) — Phase 5

Mirror sections §2–§8 of the household-plan template:

- **§ The picture → diagnosis** (if not already covered by the consequence map): holdings table
  with Value | % of household | Note; call out single-name and sector breaches; note human-capital
  overlap if still employed (§11).
- **§ Policy portfolio:** target by sleeve (Stability / Core diversified / Quality single names /
  Speculative) with explicit **single-name cap** (8–10%; ~5% employer) and **sector cap** (~20%).
  For the **core**, present the "Geographic core options" table below and let the person choose —
  don't silently default. Recommend a global core for someone unwinding single-country
  concentration, but surface the logistics and the estate-tax/PFIC notes so it's an informed pick.

**Geographic core options — show this table, then ask.** The choice drives real setup work and
tax exposure, so it belongs to the person, not to a default:

| Route | Diversification | What it takes to hold it | Tax / estate flag |
|---|---|---|---|
| **Global / All-World** (recommended for de-concentrating) | Best — ~all markets in one fund | Irish **UCITS** all-world ETF, usually via **opening IBKR**; fund from US proceeds or **LRS** from India (USD 250k/FY cap, TCS) | No US estate tax (non-US-situs); but **PFIC** if they ever become US tax-resident — unwind before moving back |
| **US-only** | Low — one country | Simplest if a US brokerage already exists; broad US index | **US estate-tax exposure** on US-domiciled ETFs for an NRA above ~$60k — prefer UCITS for new money to keep US-market exposure without the estate risk |
| **India-only** | Low — one country | Natural, no-FX; local salary/SIPs via the **onshore** wrapper | Onshore India funds get better holding-period/exemption treatment than foreign-domiciled India funds |

Whatever they pick: keep the **US estate-tax note** live while any US-domiciled holding remains,
the **PFIC note** live whenever the core is UCITS, and reflect the route's setup (IBKR, LRS,
wrapper) as explicit Setup rows in the ledger.
- **§ What to sell (and the order):** Phase 0 / 1 / 2. Harvest losses first (free, no India
  wash-sale); legacy/unrestricted lots before employer stock; highest-cost & LTCG-eligible lots
  first. For each harvest candidate, add a per-security **rebuy vs redeploy-into-index** call
  (thesis intact → rebuy immediately; thesis broken → index). Flag immaterial tidy-ups as such
  and state where their proceeds go. Do **not** propose migrating appreciated legacy holdings to a
  new wrapper — check embedded gains first and prefer "new money to the preferred wrapper."
- **§ Which lots to sell (specific-lot tax minimisation):** *If actual lot data is available*, show
  a **lot-selection table** from `scripts/lot_optimizer.py` — the exact lots to sell (vest date,
  shares, LTCG/STCG, gain, tax), the total tax, the saving vs selling oldest-first, which lots to
  **keep** (highest embedded gain, tax deferred), and any short-term lot flagged with its 24-month
  date. End with the execution line: *"instruct the broker to use specific-lot identification, not
  FIFO/average."* *If no actual lot data* (average basis only), replace the table with a visible
  callout: *"Tranche tax is estimated on average cost; lot-level minimisation needs your broker
  statement — upload it to pick the lowest-gain lots and see which to keep."* Never dress up
  average-basis numbers as lot-optimised.
- **§ Target portfolio (named securities & weights):** the output of the construction engine
  (`references/portfolio_construction.md`, run §C1 end-to-end). **Header line states the elected
  equity sleeve option** (A — index only / B — index + satellite / C — index + satellite +
  speculative, per the §C1 step-4 table the person was shown and asked). Then one table —
  Instrument | Ticker | Sleeve | Bucket | Currency | Weight % | ₹ amount | Account/PAN — weights
  summing to 100, followed by three one-line confirmations: equity total matches the Phase-4
  target, INR share matches the liability map, no cap breached after look-through. Under Option A
  the table has no satellite/speculative rows at all. Under B or C, satellite/multibagger names
  appear only with a tracker entry (thesis + exit triggers per §C4); otherwise the weight goes to
  the index. Note under the table which facts were live-verified (fund open/closed, TER, TCS) and
  on what date.
- **§ Reinvestment funding:** separate **one-off sale proceeds** (deploy into the person's chosen
  core, tax-efficiently, offshore where estate/PFIC rules favor it) from **recurring
  local-currency salary/SIPs** (the natural, no-FX way to build home-country exposure). Fund India
  exposure through the **onshore** wrapper (better holding-period/exemption treatment than a
  foreign-domiciled India fund). Offer a no-repatriation route rather than assuming repatriation.
- **§ Compliance wrapper** (callout ⚠️, only if still employed): 10b5-1 plan required for employer
  stock; confirm insider tier with stock admin.
- **§ FY tax ledger:** "already locked" table + "planned remainder" table; by PAN; across FYs;
  state **$0 US** explicitly and the effective India rate assumed. **Include an advance-tax
  instalment schedule** (`tax_rates.md` → "Advance tax on the sell ladder"): map each planned
  tranche to the instalment it falls into (15 Jun 15% / 15 Sep 45% / 15 Dec 75% / 15 Mar 100%),
  show the rupee amount due per date per PAN, and state the capital-gains proviso — a gain arising
  after an instalment date is covered by paying in the **remaining** instalments (or by 31 Mar if
  none remain), so no §234C interest applies to that shortfall. Flag the **Q4 trap**: a gain
  realised after 15 Mar still needs payment **by 31 Mar** to stay inside the §234B 90% test.
- **§ Price ladder + triggers:** baseline (calendar, non-negotiable) + upside accelerators
  (sell more at higher prices) + downside accelerator (speed up below a floor). (§7, §8)
- **§ One-page checklist:** one-line action items.
- End-footnote disclaimer.

---

## 4. Execution Ledger (.md) — Phase 6 — THE CORE DELIVERABLE

Single time-ordered table across US + India. Header note: what it consolidates, the status key
(✅ done · ◻ to-do · 🔁 ongoing), FX, and that amounts are approximate. Sections by phase, each
its own table:

**Phase 0 — Now (this FY, low/zero tax)** · **Phase 1 — this FY (with repatriation)** ·
**Phase 2 — next FY** · **Ongoing / cadence (🔁)**.

Columns for every phase table:

| # | Type | Action (one-liner) | ~Amount | Tax / note | Status |
|---|---|---|---|---|---|

- **Type** ∈ {Sell, Harvest, Reinvest, Setup, Admin, Cash-flow, Hold, Guardrail, Review, **Tax**}.
- **Advance-tax rows (`Tax`) are mandatory whenever a tranche realises a gain** — see
  `references/tax_rates.md` → "Advance tax on the sell ladder". One row per instalment date per
  PAN (15 Jun / 15 Sep / 15 Dec / 15 Mar, or "before 31 Mar" for a post-15-Mar gain), carrying the
  amount due and which tranches it covers, e.g. *"Advance tax instalment — 15 Dec, PAN A, ~₹6.2L,
  covers T2+T3 gains, Challan 280."* Never fold the payment into the sell row: it's a separate
  dated action with its own deadline and its own interest consequence if missed (§234C 1%/month;
  §234B if under 90% by FY-end).
- **India rows prefixed I1, I2…** interleaved into the right phase (distressed-name loss harvest,
  REIT/InvIT buys, FD ladder, Gold ETF, index SIPs, scheme consolidation). Add an MF
  **Regular→Direct switch** row *only if the data confirms Regular plans* — don't template that
  saving on assumption.
- **Running tax total** as an italic line under each phase table (e.g. "*FY tax locked to date:
  ~₹12L net*").
- **Admin rows to always include:** turn OFF DRIP; open 10b5-1 plan (if employed); engage
  cross-border CA; file ITR + Schedule FA; open IBKR for UCITS access.
- Add a note under the sell ladder explaining the price triggers and any surcharge-tier stop
  (e.g. "stop selling on PAN once realized gains reach ~₹50L / the ₹1 Cr line").

The ongoing section holds guardrails (caps: single ≤8%, sector ≤20%, employer ≤5%; new core →
UCITS), the buy/sell accelerators, and the review cadence (earnings + FY-ends only). End-footnote
disclaimer.

---

## 5. New Investments Tracker (.md) — Phase 6

**Only produce individual-name entries if the person elected Option B or C at the §C1 step-4
equity sleeve gate.** Under Option A the tracker is just the core-fund purchases (no per-name
entries, no §C4 checklist) — say so in the header rather than omitting the file.

Reinvestment side. Header: scope (core quality single-names inside the cap, held for LTCG,
reviewed at earnings) and that satellite/multibagger names are tracked separately. Then per
planned position:

**### TICKER — Name · CORE/SATELLITE**
- Role · Target size (with soft ceiling and the hard 8% cap) · Account (and PAN split) · Thesis ·
  Exit triggers (thesis-break conditions) · Review cadence.
- Tranche table:

| Tranche | Trigger | Amount | Status |
|---|---|---|---|
| T1 | at market / price / time | $… | ◻ / ✅ |
| T2 | ≤ price (−X%) or time | $… | ◻ |

Then a **core & quality snapshot** table (Name | Value | % household | Note) against the 8% cap,
plus a "don't fill to the cap" note (§5 look-through: the index already owns the mega-caps; reserve
deliberate top-ups for names the index under-owns; the cap is a ceiling, not a target). End-footnote
disclaimer.

---

## 6. Dashboard & Monitoring — Phase 7

**Artifact (HTML via `mcp__cowork__create_artifact`):**
- **Concentration** — household allocation donut; single-name cap-breach flags (red if >cap);
  sector-exposure bar vs the 20% line.
- **Ledger status** — Phase 0/1/2 done/pending counts (progress bars).
- **Tax this FY** — accrued vs planned; distance to the next surcharge tier; **next advance-tax
  instalment date and amount due per PAN** (15 Jun / 15 Sep / 15 Dec / 15 Mar), with a warning
  state from 1 March if realised gains aren't yet covered before the 31 March cutoff.
- **Goal buckets** — Survival / Goal / Endowment current vs target.
- **Footer** — last-updated date + data sources. **No account linking and no connector calls:**
  the page renders from the last saved ledger values with their as-of date. Do not give the
  artifact `mcp_tools` or have it `callMcpTool` a brokerage/market-data connector for quotes —
  price refreshes happen in the weekly job via `WebFetch`/`WebSearch`.

**Weekly scheduled task (`mcp__scheduled-tasks__create_scheduled_task`, default Mon 8am):** a
plan-integrity check, not a recommender. Reads the saved ledger, fetches current prices via
`WebFetch`/`WebSearch`, runs the six checks (drift 5/25 · trigger check · tax headroom ·
holding-period milestones · overdue items · mark-done prompt) across every position, and messages a
short digest.
It updates the ledger Status column on confirmation but never invents new recommendations without
the person starting a full review. If a position isn't auto-priceable (many Indian REITs/InvITs/
MFs), it flags "update manually" rather than failing the scan.
