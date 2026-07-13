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
