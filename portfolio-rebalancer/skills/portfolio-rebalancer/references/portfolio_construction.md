# Portfolio Construction Engine — from goal buckets to named securities

Read this when building the **reinvestment side** of Phase 5 (and the New Investments Tracker in
Phase 6). It turns the confirmed Gate-2 buckets into a complete target portfolio: asset classes →
currency → sleeves → **exact instrument names and weights**, including index and fixed-interest
holdings. It replaces the old single answer ("a global diversified index") with a reusable engine.

Construction principles are numbered **§C1–§C7** so you can cite them the same way as §1–§19 —
and the same rule applies: **never print a bare "§C" label in user-facing output**; translate it
to a plain-language reason in parentheses.

**Volatile facts must be re-verified live** (see §C7) before they appear in any deliverable.
Instrument names below are current as of mid-2026; TERs, fund open/closed status, and TCS rules
change. Verify with `WebSearch`/`WebFetch` at build time; if a named instrument is closed or has
been beaten on cost, substitute and say so.

---

## §C0 — Inputs the engine needs (all exist by Gate 2 — do not re-ask)

| Input | Source |
|---|---|
| Buckets + rupee sizes (Survival / Goal / Endowment) | Phase 4, confirmed at Gate 2 |
| Equity % (max tolerable drawdown × 2) | Phase 4 |
| Dated liabilities with **currency and date** | Phase 4 |
| Funding routes available: US sale proceeds · INR income/SIP capacity · LRS headroom used this FY | Phases 1–5 |
| Account map: US broker, IBKR (open?), India demat + MF folios, PANs in household | Phases 1–2 |
| Employer-stock constraints (still employed? 10b5-1?) | Phase 1 |
| Existing holdings for look-through (§5) | Phase 2 snapshot |

---

## §C1 — The construction sequence (run in this order, every time)

1. **Currency before assets.** Price each liability in its own currency and date. The INR target
   = PV of India-based liabilities ÷ household total; the remainder is portable and defaults to
   the global core (§15 — assets should live in the currency of the spending they fund). If the
   settling country is undecided (Phase 1), keep the portable share high and skip heavy INR
   lock-ins.
2. **Asset classes per bucket** from the §C2 matrix — each bucket gets its own mix; never apply
   one blended mix to the whole corpus.
3. **Aggregate** the bucket mixes into one household target table (asset class × currency).
4. **Equity sleeve election — ASK, don't default.** Before splitting equity into sleeves, show
   the person this table and get an **explicit choice**. Never infer it from goal size, risk
   tolerance, or the fact that a concentrated position is being unwound — those decide *how
   much* equity, not *how* it's structured:

   | Option | Sleeves | What it means | Effort & risk |
   |---|---|---|---|
   | **A — Index only** | Core only | 100% of the equity sleeve sits in the diversified index core; no individual stock-picking | Lowest effort, no single-name risk beyond the index, matches the market |
   | **B — Index + quality satellite** | Core + Quality satellite (≤20% of equity) | A capped sleeve of individual names that pass the full §C4 quality checklist (moat, balance sheet, margin of safety); reviewed at earnings | Moderate effort; adds single-name risk, capped at 8%/name (5% employer) |
   | **C — Index + satellite + speculative (multibagger)** | Core + Quality satellite (≤20%) + Speculative (≤10%, carved only from Endowment) | Adds a small, capped sleeve for high-conviction, high-uncertainty bets, ≤2%/name; expect most to fail | Highest effort and risk; needs active monitoring and a written exit rule per name |

   Lean towards recommending **A** for anyone who says they don't want to pick stocks or won't
   review positions at earnings — a satellite sleeve nobody tends is worse than no sleeve. Only
   build B or C for someone who actively wants an individual-name sleeve. Log the choice; it
   decides which of the next step's branches runs and whether §C4 is invoked at all.
5. **Split equity into sleeves per the elected option**, with hard caps:
   - **Option A:** Core = 100% of equity. No quality-satellite or speculative rows in the target
     table. Skip §C4 entirely — there are no individual names to gate.
   - **Option B:** Core ≥ 80% of equity. Quality satellite ≤ 20% of equity — individual names
     that pass the **full §C4 checklist (Gates 1–6)**; each ≤ 8% of household (employer ≤ 5%),
     sector ≤ 20% (§5, §11). No speculative sleeve.
   - **Option C:** Core ≥ 70% of equity. Quality satellite ≤ 20% of equity (as Option B).
     Speculative / multibagger ≤ 10% of equity, each name ≤ 2% of household, carved only from
     Endowment — Gates 1–6 plus the multibagger profile.
   - **Look-through applies in every option** (§5): direct + index exposure is the real
     position. Don't buy a satellite name the core already owns 4% of.
6. **Build fixed interest as a liability-matching ladder**, not a yield hunt: match instrument
   maturity/duration to the liability date; **sovereign/AAA only** for Survival and Goal money
   (credit risk on the safety bucket is uncompensated — §2); take equity risk in equities, not in
   credit.
7. **Select instruments** from the §C3 menu, filtered by account, currency, and funding route.
8. **Emit the target table** — Instrument | Ticker | Sleeve | Bucket | Currency | Weight % |
   ₹ amount | Account/PAN — weights sum to 100. Header states which equity option (A/B/C) was
   elected. This is the format the Rebalancing Plan and the New Investments Tracker consume.
9. **Fund it by the cheapest route** (§4, §6): US sale proceeds stay offshore → UCITS core on
   IBKR (no LRS, no TCS, no US estate exposure). INR income → onshore SIPs (the natural, no-FX
   way to build the INR share). Fresh LRS only if offshore proceeds are insufficient — flag
   **20% TCS above ₹10L/PAN/FY for investments** (adjustable against tax at ITR, but it's a
   cash-flow cost; spread across PANs and FYs like the sell side).

---

## §C2 — Asset-class matrix by bucket

| Bucket | Equity | Fixed interest | Gold | Real assets (REIT/InvIT) | Cash/liquid | Why |
|---|---|---|---|---|---|---|
| **Survival — drawing now** (or <3y to withdrawals) | 35–50% | 40–55% ladder | 0–5% | 0–10% income-producing | ~2 years of spend | Sequence-of-returns is the killer; the ladder + cash fund withdrawals so equity is never sold in a crash |
| **Survival — salary-covered, withdrawals >5y away** | 60–75% | 20–30% | 0–5% | 0–10% | lean (income covers) | The floor can stay growth-tilted early and glide defensive as withdrawals approach (per Phase 4) |
| **Goal — dated, <5y, INR** | glide 30% → 0% | glide 60% → 100% (maturity ≤ goal date) | 0 | 0 | 100% liquid by T-12 months | A dated rupee bill is bond-shaped; equity inside 5y is a coin-flip on the date |
| **Endowment** | 80–90% | 0–10% | 0–5% | 0–10% | 0 | Long horizon absorbs drawdowns; this is where the satellite and speculative sleeves live |

Gold is optional ballast, never > 5–10% of household. Real assets cap ~10% of household across
all REITs/InvITs combined — they are equity-like in a crash, so count them against risk, not
against the ladder.

---

## §C3 — Instrument menu (the named securities)

Filter by account and funding route; verify each name live (§C7) before it enters a deliverable.

### Global equity core (Endowment + portable share) — Irish UCITS on IBKR

| Instrument | Ticker | ~TER | Note |
|---|---|---|---|
| Amundi Prime All-Country World Acc | **WEBN** | 0.07% | Cheapest all-world; newer/smaller — confirm domicile (Irish) and size at buy |
| Invesco FTSE All-World Acc | **FWRA** | 0.15% | Same index as Vanguard at lower cost |
| Vanguard FTSE All-World Acc | **VWRA** | 0.22% | Largest/most liquid; the safe default |

Pick **one**, not all three. Irish domicile = no US estate-tax exposure and 15% treaty
withholding inside the fund (§17); accumulating share class = no dividend admin in India (but
gains remain taxable on sale — no deferral of Indian CG). **PFIC flag stays live** while any
UCITS is held (§17). **India-listed international funds are NOT the route:** SEBI's ~$7bn
industry cap keeps most closed to fresh money — check live, but plan on IBKR. US-domiciled
ETFs (VTI/VOO) only for money already in a US account that won't move soon, with the estate-tax
note attached.

### India equity core (INR share) — Direct plans only

| Instrument | Type | Note |
|---|---|---|
| Nifty 50 index fund — Direct-Growth (UTI / HDFC / ICICI, lowest tracking difference) | Core | The INR core workhorse |
| Nifty Next 50 index fund — Direct-Growth | Core tilt | Completes large-cap coverage; ~15–25% of India core |
| Midcap 150 index fund — Direct-Growth | Optional tilt | ≤ 20% of India core; higher drawdowns |
| One active flexi-cap (e.g. Parag Parikh Flexi Cap — Direct) | Optional | ≤ half of India core; only if the person wants active at all |

### Fixed interest — USD side

| Instrument | Ticker | Note |
|---|---|---|
| iShares 0–3 Month Treasury ETF | **SGOV** | Parking + USD ladder short end; US-situs — keep small or prefer UCITS money-market equivalent if estate exposure is a concern |
| Direct US T-bills/notes ladder on IBKR | — | Cleanest liability match for USD needs; no fund wrapper |

### Fixed interest — INR side (the ladder)

| Instrument | Role | Note |
|---|---|---|
| Target-maturity gilt/SDL index funds (Bharat Bond / gilt 20XX series), maturity ≤ liability date | Goal + Survival ladder rungs | Hold to maturity → near-deterministic INR outcome; sovereign only |
| Constant-maturity gilt fund | Survival long rung | Duration risk — size to horizon |
| Bank FD ladder (within DICGC limits per bank) | 0–2y rungs | Simple, known-date; ladder across banks |
| Arbitrage fund — Direct | <1y parking | Equity taxation, FD-like risk |

### Gold + real assets (optional ballast/income)

| Instrument | Note |
|---|---|
| Gold ETF (e.g. GOLDBEES) or gold savings fund | New SGB issuance discontinued — secondary-market SGBs only if yields make sense |
| Listed REITs (Embassy, Mindspace, Brookfield India) | Income + real estate without a second flat; distribution tax is messy — flag CA |
| Listed InvITs (IndiGrid, Powergrid InvIT) | Yield with concentration in a few assets; cap tight |

### Speculative / multibagger sleeve

**No named picks in this file — by design.** Names change; the discipline doesn't. Every name
must pass §C4 in writing before a rupee moves, and enters the Satellite/Multibagger tracker with
its thesis and exit triggers.

---

## §C4 — Security selection checklist (Quality satellite + Speculative sleeves)

**Only runs if §C1 step 4 elected Option B or C.** Under Option A there is no individual-name
sleeve to gate — skip this section entirely and put the full equity allocation in the index core.

### Candidate sourcing (before Gate 1 runs on anything)

There is no bundled stock screener — `WebSearch`/`WebFetch` can research **one named company**
well; they cannot reliably scan thousands of tickers for moat, ROCE, debt, and valuation. Never
attempt a whole-market scan or silently invent a "top picks" list. Source candidates narrowly,
by one of two paths:

- **The person names a specific company.** Go straight to Gate 1 with that name — no sourcing
  step needed.
- **The person names a sector or theme instead** (e.g. "semiconductors," "Indian private banks,"
  "AI infrastructure") — build a **short list, not a scan**:
  1. `WebSearch` for that sector/theme's established leaders (sector ETF holdings pages, index
     provider fact sheets, or recent analyst sector roundups are better sources than blogs or
     promotional content) and take the top **3–6 by market cap or index weight** — sufficiently
     liquid, covered names, not obscure micro-caps surfaced from a single low-quality source.
  2. Run **Gates 1–6** (plus the multibagger profile, if sourcing for the Speculative sleeve) on
     every name in the short list — do not pre-select a "winner" before gating; let the gates
     decide.
  3. Present the **shortlist as a ranked table** (name, which gates passed/failed, one-line
     verdict) and let the person pick from the names that passed. Names that failed stay in the
     table with the reason, so the person sees the discipline, not just a winner.
  4. **Cap the shortlist at 6.** Diligence on 4–6 names in writing beats a shallow pass over
     twenty; if the theme is broad enough to need more, ask the person to narrow it first.
- **If asked for something broader than a sector** ("give me some growth ideas," "what should I
  buy") **with no theme at all** — do not invent one. Ask the person to name a sector, theme, or
  specific company first. An unrequested, unbounded search is exactly the "whole-market scan"
  this section rules out.

**Fundamentals data-quality note:** Gates 2–5 need real financial-statement figures (ROCE, net
debt/EBITDA, promoter pledge, owner earnings). `WebSearch` summaries of financials can be stale,
approximate, or wrong.

For **US-listed** candidates, prefer **SEC EDGAR** (`data.sec.gov`) — official, no account or API
key, and every value carries its form (10-K/10-Q), fiscal period, and filing date, which is
exactly the provenance a gate verdict needs. Two practical constraints (both verified):

- It serves **raw XBRL concepts, not ratios.** There is no ROCE or net-debt/EBITDA field — fetch
  the component tags (`Assets`, `Liabilities`, `OperatingIncomeLoss`, `StockholdersEquity`, …)
  and compute the ratio yourself, showing the inputs.
- **Responses are very large.** A single `companyconcept` call returns the full history back to
  ~2009 for that tag. Do not read several of these into context across a 6-name shortlist —
  fetch per-concept and take only the latest periods, or pull `companyfacts` and parse it in the
  sandbox with a script rather than reading it inline.

Endpoint shape: `https://data.sec.gov/api/xbrl/companyconcept/CIK{10-digit-zero-padded}/us-gaap/{Tag}.json`.
There is **no EDGAR equivalent for India-listed names** — those fall back to company filings/
annual reports via `WebFetch`, with the same sourcing discipline.

Whatever the source, state it and its as-of date for any figure that drives a gate verdict; if a
number can't be found with reasonable confidence, say so explicitly rather than estimating it
silently — an unverifiable Gate 2–5 input should fail that gate, not pass on a guess.

This embeds the value-investing canon (Graham, Buffett, Munger, Fisher, Lynch) as **gates, not
vibes**. A name must pass **every gate in its tier**, in writing, in the tracker. Any gate fails →
**the index gets the money.** That default is the margin of safety in process form.

**Gate 1 — Circle of competence.** Can the person explain how the business makes money, who pays,
and what breaks it, in three sentences? No → stop.

**Gate 2 — Business quality.** Durable moat you can name (network, switching cost, brand, cost,
regulation); ROCE/ROIC sustainably above cost of capital; a reinvestment runway (quality without
reinvestment is a bond, not a compounder).

**Gate 3 — Balance sheet survival.** Survives a bad cycle without dilution: net debt/EBITDA
comfortably low for the sector, interest cover strong, no repeated equity raises to fund
operations. (Taleb/§Part-IV: survive first.)

**Gate 4 — Management & capital allocation.** Owner-operator or proven allocator; capital goes to
the highest-return use (reinvest, buy back cheap, dividend) rather than empire-building; clean
related-party record. In India, promoter pledge % is a hard screen.

**Gate 5 — Valuation with margin of safety.** Estimate conservative intrinsic value (owner
earnings ÷ (required return − credible growth); required return ≥ 10-year G-Sec + 4–5% equity
premium). Buy only at a **≥ 30% discount** to that conservative number. The margin of safety
covers being wrong on the thesis — it is not an "extra return" bonus.

**Gate 6 — Growth kickers (free optionality).** Identify what could make the base case *too low*
— new product line, category expansion, operating leverage — and confirm you're **not paying for
it**. Kickers you pay for aren't kickers; they're the bull case at full price.

**Multibagger profile (Speculative sleeve only, on top of Gates 1–6):** small revenue base with a
long runway (large addressable market, low current share); unit economics already positive and
improving; high insider ownership with skin in the game; the market ignoring it for a reason you
can name and reject. Accept that most fail — which is exactly why each is ≤ 2% and the sleeve is
capped (§7: size so both futures are survivable).

**Position sizing & entry.** Start at 1–2% of household; add on **thesis confirmation** (results,
execution), never on price momentum; tranches per §8. Cap: 8% single name, 5% employer, sector
20%, always look-through (§5).

**Sell rules (write them at buy time, §8):** thesis broken → exit regardless of price; cap
breached → trim back per §3/§5; a strictly better use of the capital at a wide gap → switch.
**Never sell on price noise alone; never average down into a broken thesis (§9).**

**Sleeve kill-switch (honesty mechanism):** track the satellite + speculative sleeves against the
core in the dashboard. If the combined sleeve trails the core over a rolling **3 years**, the
default recommendation flips to folding it into the core — the person may overrule, but the
scoreboard gets said out loud.

---

## §C5 — Worked template (illustrative shape, engine recalculates every time)

Example: ₹10 Cr household, salary covers spending, no dated <5y goal, drawdown tolerance 35% →
equity ≈ 70%, INR-liability share ≈ 40%, and the person **elected Option C** (index + satellite +
speculative) at the §C1 step-4 gate. **Never copy these weights — rerun §C1 on the actual buckets
and the actual elected option.** Weights are of household total:

| Sleeve | Instrument (example) | Currency | Weight |
|---|---|---|---|
| Global core | WEBN or VWRA (Irish UCITS, IBKR) | USD/global | 34% |
| India core | Nifty 50 index Direct + Next 50 | INR | 18% |
| Quality satellite | 2–4 names passing §C4 | mixed | 10% |
| Speculative / multibagger | ≤ 3 names, ≤2% each | mixed | 4% |
| Ex-employer stock retained | AMZN etc. at the cap | USD | 5% |
| INR ladder | Target-maturity gilts + FD ladder | INR | 17% |
| USD short duration | SGOV / T-bill ladder | USD | 5% |
| Gold | GOLDBEES | INR | 3% |
| REIT/InvIT | Embassy / IndiGrid | INR | 4% |

**If Option A had been elected instead:** the Quality satellite (10%) and Speculative (4%) rows
disappear and their 14% folds into Global/India core. **If Option B:** only the Speculative (4%)
row disappears and folds into the core.

Sanity checks the engine must run on any emitted table: weights sum to 100; equity (incl.
real assets) matches the Phase-4 equity target ±5pp; INR share matches the liability map ±5pp;
no cap breached after look-through; every satellite name has a tracker entry with thesis + exit
triggers; every ladder rung has a maturity ≤ its liability date.

---

## §C6 — Maintenance rules (feed the dashboard + weekly check)

- Rebalance on **5/25 bands** (§3), cheapest lever first (§4): new SIPs → underweights before
  any sell.
- Caps are **ceilings, not targets** — don't fill every satellite to 8%.
- **Annual cost audit:** re-check TERs and tracking difference; switch only when the saving beats
  the exit tax (§6 — and don't migrate appreciated holdings just for a cheaper wrapper).
- Ladder roll: as a rung matures, roll to the far end unless a liability consumes it.
- Re-run §C1 (not just drift bands) when life changes: settling-country decision, new dated goal,
  income stop, RNOR/residency change, or the person wants to change their equity sleeve election
  (e.g. drop from Option C to Option A — wind down the speculative sleeve into the core rather
  than freezing it).

## §C7 — Verify live before naming in output (never trust this file's snapshot)

fund open/closed status (India international funds vs the SEBI cap) · TERs and fund domicile ·
LRS/TCS thresholds and rates · SGB secondary availability · REIT/InvIT distribution mix ·
treaty withholding rates · whether a named fund still exists at all.

---

*Everything here is decision-support, not investment advice; named instruments are examples of a
category, not recommendations. Confirm tax, FEMA/LRS, and estate specifics with a cross-border CA
before executing.*
