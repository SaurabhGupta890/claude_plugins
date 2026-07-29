# Tax Rates & Cross-Border Treatment — India ROR selling US shares as a US NRA

*Decision-support, not tax advice. Rates change every Union Budget. Always end any tax output
with: "confirm effective rates and your residency with a cross-border CA before executing."*

This file is the single source for every tax number the skill states. It covers the **ROR + NRA**
case only. If the person is RNOR or a US tax resident, the skill's scope guard stops the journey
(see SKILL.md).

---

## The one fact most people don't know: $0 US capital-gains tax

A **Non-Resident Alien (NRA)** pays **no US capital-gains tax on selling US stocks.** The gain is
outside the US net entirely. So for the person this skill serves, the whole tax question
collapses to the **India side** — the gain is taxed **once**.

- **US dividends** are still withheld — 30%, reduced to **25% under the India–US treaty** if a
  W-8BEN is on file. (This is about dividends, not the capital gain.)
- **US estate tax is the exception to watch.** US-situs assets (US-domiciled stocks and ETFs) held
  by an NRA are exposed to US estate tax above only a **~$60,000 exemption** (vs ~$13M for US
  persons). This is a reason to (a) diversify a large long-held US position and (b) route **new
  core money into Irish-domiciled UCITS ETFs** (non-US-situs → no US estate tax; 15% vs 25%
  dividend withholding). Flag whenever US-domiciled ETF/stock holdings are large.

---

## India capital-gains on foreign (US) shares — post-Budget-2024

**Holding period:** long-term if held **> 24 months**, measured **from the vest date** for RSUs.
Otherwise short-term.

| Type | Rate | Notes |
|---|---|---|
| **LTCG** (>24 mo) | **12.5% flat**, no indexation | The ₹1.25L exemption for 112A does **not** apply to foreign shares. |
| **STCG** (<24 mo) | **Slab rate** (up to 30% + surcharge + cess) | Strong reason to cross the 24-month line where risk allows; route to the lower-income PAN. |

On top of the base rate, **surcharge** and **cess** stack (below).

### Surcharge on capital gains (individuals)

| Total income (incl. gains) | Surcharge — normal income | Surcharge — capital gains under §111A/112/112A |
|---|---|---|
| ≤ ₹50 lakh | 0% | 0% |
| ₹50L – ₹1 crore | 10% | 10% |
| ₹1 crore – ₹2 crore | 15% | 15% |
| ₹2 crore – ₹5 crore | 25% | **capped at 15%** |
| > ₹5 crore | 37% | **capped at 15%** |

The surcharge on 111A/112/112A capital gains is **capped at 15%**, even when other income would
attract 25–37%. So for LTCG the *rate* barely moves once above ₹1 crore — but STCG taxed at slab
is fully band-sensitive.

**Health & education cess:** **4%** on (tax + surcharge), always.

### Effective LTCG rate — the ~15% number

```
Effective LTCG = 12.5% base × (1 + surcharge) × (1 + cess)
Top case:       12.5% × 1.15 (15% surcharge cap) × 1.04 (cess) = 14.95%  ≈ 15%
No surcharge:   12.5% × 1.00 × 1.04                              = 13.0%
10% surcharge:  12.5% × 1.10 × 1.04                              = 14.3%
```

Use **~14.95% (round to ~15%)** as the headline effective LTCG rate for a high-income household;
use 13% if the seller's total income keeps them under ₹50L (e.g. gains routed to a no-other-income
PAN). State which surcharge tier you assumed.

### Worked example (per $100k of LTCG, FX ~94.6)

```
$100,000 gain  ≈ ₹94.6 lakh
India LTCG @ 14.95%   ≈ ₹14.1 lakh  (~$14,950)
US tax                =  $0  (NRA)
```

*This example converts a dollar gain at one rate for illustration only. The actual taxable gain
is computed in rupees under Rule 115 — see below, it is usually **larger**.*

---

## FX for the tax computation — Rule 115 and the SBI TT buying rate

**The taxable gain is a rupee number, not a dollar number converted at today's rate.** Rule 115 of
the Income-tax Rules requires conversion at the **State Bank of India telegraphic-transfer buying
rate (TTBR)**, and for **capital gains** the specified date is the **last day of the month
immediately preceding the month of transfer**. A sale on 25 July uses the **30 June** TTBR — not
the trade-date spot rate, not a broker's rate, not an average.

**Two legs, two dates (this is where the money is).** The dominant practice for foreign shares —
and the one consistent with how the RSU perquisite was already taxed — converts each leg at its
own month-end TTBR:

- **Cost of acquisition** = vest/purchase FMV × TTBR of the month-end **preceding the vest**. For
  RSUs this is the same rupee figure the employer already used to compute the perquisite, so the
  basis is *already fixed in INR* — it does not get re-translated at today's rate.
- **Sale consideration** = sale price × TTBR of the month-end **preceding the sale**.
- **Gain = rupee sale − rupee cost.**

**Consequence: rupee depreciation is itself taxable.** Because the basis is locked at the old,
stronger rupee rate, INR depreciation over the holding period lands inside the taxable gain. For a
lot vested when USD/INR was ~74 and sold near ~95, the rupee gain runs **30–40% higher** than
"dollar gain × today's FX." **Never quote a dollar gain converted at a single current rate as if
it were the taxable figure** — it materially understates the tax and the person will be short at
the advance-tax date.

*(A minority "literal" reading converts the net dollar gain once, at the sale-month rate, ignoring
currency movement — it produces a lower number. Flag that the component-wise method above is the
common practice and what the perquisite basis implies, and leave the final call to the CA. Say
which method any figure used.)*

**Sourcing the rates — bundled data first, live lookup for the gap.**

A dataset of **daily RBI reference rates** (USD/GBP/EUR/JPY) ships with this skill at
`references/rbi_ref_rates/`, with `scripts/fx_lookup.py` to query it. The script does the Rule 115
month-shift for you: give it the transaction date, it returns the **preceding** month-end rate,
resolved to the **last published trading day** of that month (RBI skips weekends/holidays — e.g.
December 2020 resolves to the 29th, not the 31st). Never construct a calendar month-end yourself.

```
python3 scripts/fx_lookup.py --date 2020-08-15            # vest-leg rate
python3 scripts/fx_lookup.py --dates 2020-08-15,2026-01-20 --json
python3 scripts/fx_lookup.py --coverage                   # what the bundled data spans
```

**These are RBI reference rates, NOT SBI TTBR — label them honestly.** The RBI reference rate is a
mid-market benchmark; a TT *buying* rate sits slightly below it (the bank's spread), so figures
derived from this dataset are a **close proxy, off by roughly 0.05–0.3% of the gain**. That's fine
for planning, sizing tranches, and comparing options. It is **not** the statutory number. Any
output using it must say **"RBI reference rate (proxy for SBI TTBR) — confirm the exact TTBR with
your CA before filing"**, and must never be captioned "SBI TTBR".

**Coverage is finite — outside it, look up live and say so.** The bundled data spans a fixed
range (run `--coverage` to see it; do not assume it extends to today). For any month-end it
doesn't hold — typically the **sale leg** of a current-FY trade — the script returns
`found: false` with the month it needs. Then look that rate up with `WebSearch`/`WebFetch` and
pass it in explicitly. **Never carry forward the last available rate**; FX moves materially and a
stale rate silently mis-states the gain. When a plan mixes both sources, mark per rate which came
from the bundled dataset and which from a live lookup.

Whatever the source, **state each rate with its month-end date** in the output. Do not
interpolate, do not substitute a spot rate, and do not carry one rate across lots vested in
different months. Schedule FA reporting uses its own prescribed rates — don't reuse the
capital-gains rate there without checking.

**Every derived rupee figure inherits this.** Lot-level tax, tranche tax, surcharge-tier
placement, and the advance-tax instalments below all move when the FX treatment changes — so
resolve the FX method *before* sizing tranches to a surcharge threshold.

---

## The levers that shape the trade (not whether, but when/how/where)

1. **Route to the right PAN (§18).** LTCG surcharge is capped at 15% so the *rate* barely moves,
   but **STCG is at slab and band-sensitive** — push short-term items and as much gain as
   practical onto the lower-income PAN (e.g. a spouse whose only income is capital gains, sitting
   in low slabs). In a joint account, the funding/ownership split drives each PAN's band — settle
   it with the CA.
2. **Split across two financial years (Apr–Mar).** Not mainly about the LTCG rate (capped) — it
   smooths cash outflow and keeps any **slab-rate (STCG)** items in lower bands. Sketch a two-FY
   forward tax picture before deciding year-one size.
3. **Hold the 24-month line.** The expensive lots are the *short-term* ones (slab). Let recent
   lots season past 24 months where the risk allows; sell the seasoned, LTCG-eligible lots first.
4. **Harvest losses freely — no India wash-sale rule.** India has **no wash-sale rule**: sell a
   loser to crystallize the loss and rebuy the *same* name immediately, no 30-day wait. Each
   harvest only captures the **new** decline below your most recent basis (the rebuy resets basis
   lower), so it only adds value if the stock keeps falling. A US-form wash-sale disallowance
   (e.g. on a Schwab 1099) does **not** carry over — the loss is still fully deductible in India.
5. **Sell RSUs at/near vest (§12).** A freshly vested lot has almost no capital gain (basis = vest
   price, already taxed as salary/perquisite at slab). Selling at vest costs almost nothing in
   capital-gains tax. Waiting "to save tax" inverts this — the gain, and the tax, only build.

---

## Advance tax on the sell ladder (the timing layer most people miss)

Capital-gains tax isn't due at ITR filing — it's due in **quarterly advance-tax instalments**
during the FY the gain is realised. A large sell ladder creates real payment dates, and the
ledger must carry them or the person gets an interest bill they never saw coming.

**Instalment schedule** (cumulative % of the FY's total tax liability):

| Due date | Cumulative % due |
|---|---|
| 15 Jun | 15% |
| 15 Sep | 45% |
| 15 Dec | 75% |
| 15 Mar | 100% |

**The capital-gains proviso — this is the key relief, state it plainly.** Capital gains can't be
estimated before they happen, so the §234C shortfall is **ignored** for a gain that arose *after*
an instalment date, **provided** the full tax on that gain is paid in the **remaining instalments
due after the sale**, or — if no instalment remains — **before 31 March** of that FY. So a sale in
February doesn't retroactively breach the June/September/December instalments; it must be covered
by the 15 March instalment (or by 31 March if the gain arose after 15 March).

**Interest if you miss it:**
- **§234C** (instalment shortfall): 1% per month, 3 months per missed instalment; 1 month for the
  15 March instalment.
- **§234B** (under-payment overall): 1% per month from 1 April of the following FY until paid,
  triggered if **less than 90%** of total tax liability was paid by FY-end. **A large Q4 gain that
  is not paid by 31 March exposes the person to 234B even where 234C is relieved** — the proviso
  covers instalment timing, not the year-end 90% test.

**What the plugin must do with this:**
1. **Map each planned sell tranche to the instalment it falls into** — for each tranche, state the
   realised gain, the tax on it, and the **date it must be paid by** (the next instalment due date
   after the sale, or 31 March if none remains).
2. **Add advance-tax payment rows to the execution ledger**, per PAN, as their own `Tax` rows —
   dated, with amounts — not folded into the sell row. These are actions with deadlines, exactly
   like the trades.
3. **Flag the Q4 trap:** gains realised after 15 March still need payment **by 31 March** to stay
   inside the 90% test. Selling on 28 March leaves days, not months.
4. **Re-total when the ladder shifts.** If a tranche moves across an instalment boundary or FYs,
   recompute the affected instalments — this is a live schedule, not a one-time table.
5. Payments go via **Challan 280** (self-assessment/advance tax) per PAN. Household splits mean
   **separate instalment tracks per PAN** — never one blended number.
6. Always close with the CA line: instalment sizing depends on the person's *total* FY income
   (salary, interest, other gains), not just this ladder — **confirm the amounts with the CA
   before each payment date.**

---

## Compliance / reporting (ROR obligations)

- **Schedule FA (Foreign Assets):** as an ROR, disclose **all** foreign holdings and report every
  gain. Penalties for omission are severe and **independent of tax due** — a non-negotiable admin
  row in the ledger.
- **Form 67 (Foreign Tax Credit):** file *before* the ITR to claim a credit under the DTAA. For a
  pure NRA stock sale there's **no US tax to credit** (it's mainly relevant for dividends and RSU
  perquisite income), but note it where dividends are involved.
- **Two calendars:** US tax year is Jan–Dec; India's is Apr–Mar. Map each tranche to both so gains
  don't bunch into one surcharge tier.
- **RSU double-taxation reminder:** at vest, full value taxed as salary (perquisite, slab) —
  usually paid via sell-to-cover. At sale, only the gain *above vest price* is capital gain. Basis
  is the vest price, not zero. Confusing the two causes costly over-holding.

---

## Cross-border wrapper & mobility flags (surface by default when the condition holds)

These recur as things people only discover by asking. Surface each whenever its trigger holds —
don't wait to be probed.

- **PFIC — the catch on non-US-domiciled funds.** UCITS (Irish-domiciled) ETFs are exactly right
  for an NRA (no US estate tax, lower dividend withholding). But a UCITS fund is a **PFIC** under
  US law: if the person **is or becomes a US tax resident** (moves back, green card,
  substantial-presence), PFICs carry punitive US tax (excess-distribution regime or mark-to-market)
  plus an annual **Form 8621** per fund. So: fine to hold as an NRA; a landmine the moment US tax
  residency returns. Guidance whenever recommending UCITS: *"if a move back to US tax residency is
  ever on the table, unwind PFICs before you trigger residency."* This is a standing forward-risk
  note; it does not change v1's ROR+NRA scope.
- **Repatriation / capital controls (FEMA + LRS).** Moving money into India (or a resident moving
  money out) runs through FEMA. The **Liberalised Remittance Scheme (LRS)** caps *outward*
  remittance by a resident individual (currently USD 250,000 per financial year) and, above
  thresholds, attracts **TCS** — relevant if funding an IBKR/UCITS position from India. Bringing
  US proceeds *into* India as an ROR is generally permitted but must be routed and documented
  correctly. Always offer a **no-repatriation route** where one exists (keep the diversified core
  offshore in UCITS rather than forcing it onshore) instead of assuming repatriation is wanted.
  Confirm current LRS/TCS limits and process with the CA.
- **Onshore vs offshore wrapper for India exposure.** Indian-equity exposure bought via a
  *foreign-domiciled* ETF is often taxed **worse** than the *onshore* equivalent (Indian equity
  MFs/ETFs get the 12-month LTCG threshold and 112A treatment; a foreign-domiciled India fund can
  fall under the 24-month foreign-asset rules with no 112A exemption). Default India exposure to
  the **onshore** wrapper for a resident; compare before choosing.

---

## Quick-reference constants

| Constant | Value |
|---|---|
| LTCG base rate (foreign shares) | 12.5% |
| Surcharge cap on 111A/112/112A gains | 15% |
| Cess | 4% |
| Effective LTCG (top band) | ~14.95% |
| Effective LTCG (no surcharge) | 13.0% |
| LTCG holding-period threshold (foreign) | 24 months (from vest date for RSUs) |
| US capital-gains tax for NRA | $0 |
| US dividend withholding (treaty, W-8BEN) | 25% |
| US estate-tax exemption for NRA (US-situs) | ~$60,000 |

*Verify every figure with a cross-border CA before executing. Budget changes can move rates and
thresholds each year.*
