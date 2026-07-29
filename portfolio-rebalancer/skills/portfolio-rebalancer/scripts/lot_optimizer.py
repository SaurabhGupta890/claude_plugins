#!/usr/bin/env python3
"""
lot_optimizer.py -- specific-lot identification to MINIMISE the India capital-gains tax on
trimming a concentrated US position. Use ONLY when the person has uploaded actual lot-level vest
data (broker statement). With average-basis-only inputs (Path A rough map), do NOT run this —
call out in the plan that lot-level minimisation needs the actual statement.

The idea: to sell N shares while realising the least tax, sell the lots with the lowest
tax-per-share first (usually seasoned LTCG lots with high cost basis) and KEEP the low-basis /
high-gain lots. For a partial trim (reduce-to-cap) this genuinely lowers the tax; for a full exit
it mainly sets the cross-financial-year sequencing.

FX -- Rule 115 (read references/tax_rates.md "FX for the tax computation" before using this).
The taxable gain is a RUPEE number. Each leg converts at the rate for the month-end PRECEDING
that leg's date -- statutorily the SBI TT buying rate:

    gain per share (INR) = current_price * sale_fx  -  vest_price * vest_fx

Get both rates from scripts/fx_lookup.py, which does the month-shift and last-published-day
resolution. NOTE: that helper serves bundled *RBI reference rates*, a close PROXY for SBI TTBR
(off ~0.05-0.3%) -- so label any output "RBI reference rate (proxy for SBI TTBR), confirm with
CA", never "SBI TTBR". This script only implements the METHOD; the SOURCE is the caller's to
state.

Because the basis is locked at the older (stronger-rupee) rate, INR depreciation over the holding
period is itself taxable -- this typically runs 30-40% ABOVE the naive
"(current - vest) * today's FX". Passing a single blended `fx` understates the tax materially, so
supply `sale_fx` and a per-lot `vest_fx`. If `vest_fx` is omitted the script falls back to the
single rate for that lot and marks it fx_approx=True -- treat any such figure as an estimate, not
a tax number.

Rate is the LTCG rate if the lot is held > 24 months (long-term for foreign shares), else the
STCG slab rate.

Input JSON (file arg or stdin):
  {
    "fx": 94.6,                   # fallback only; used when sale_fx / vest_fx are absent
    "sale_fx": 94.6,              # month-end rate BEFORE the sale month (fx_lookup.py)
    "current_price": 240.27,
    "as_of": "2026-07-13",
    "ltcg_rate": 0.1495,          # ~14.95% effective; confirm with CA
    "stcg_rate": 0.35,            # slab; route to lower-income PAN
    "sell_shares": 2387,          # how many to sell (e.g. reduce-to-cap excess, or full holding)
    "lots": [
      # vest_fx = month-end rate BEFORE that lot's vest month (fx_lookup.py)
      {"id": "L1", "vest_date": "2020-08-15", "shares": 520, "vest_price": 155, "vest_fx": 74.9},
      {"id": "L2", "vest_date": "2022-08-15", "shares": 473, "vest_price": 130, "vest_fx": 79.5}
    ]
  }

Usage:
  python3 lot_optimizer.py plan.json            # readable table
  python3 lot_optimizer.py plan.json --json      # JSON for the plan/ledger builder
"""

import argparse
import datetime as dt
import json
import sys


def _d(s):
    return dt.datetime.strptime(s[:10], "%Y-%m-%d").date()


def _months(a, b):
    return (b.year - a.year) * 12 + (b.month - a.month) - (1 if b.day < a.day else 0)


def _add_months(d, n):
    m = d.month - 1 + n
    y = d.year + m // 12
    return dt.date(y, m % 12 + 1, min(d.day, 28))


def cr(x):
    return f"Rs {x/1e7:.2f} Cr" if abs(x) >= 1e7 else (f"Rs {x/1e5:.1f} L" if abs(x) >= 1e5 else f"Rs {x:,.0f}")


def enrich(lots, cur, fx, as_of, ltcg, stcg, sale_fx=None):
    """Rule 115: each leg at its own preceding month-end rate. sale_fx/vest_fx default to `fx`
    (single-rate fallback) and the lot is flagged fx_approx so callers never present it as
    a tax figure."""
    s_fx = sale_fx if sale_fx else fx
    out = []
    for lot in lots:
        vd = _d(lot["vest_date"])
        mo = _months(vd, as_of)
        is_lt = mo >= 24
        v_fx = lot.get("vest_fx")
        approx = v_fx is None or sale_fx is None
        v_fx = v_fx if v_fx else fx
        # component-wise: rupee sale consideration minus rupee cost basis (can be negative)
        gps = cur * s_fx - lot["vest_price"] * v_fx
        rate = ltcg if is_lt else stcg
        tps = max(gps, 0) * rate                        # tax per share (losses -> 0 tax, offset elsewhere)
        out.append({
            "id": lot.get("id", lot["vest_date"]),
            "vest_date": lot["vest_date"], "shares": lot["shares"],
            "vest_price": lot["vest_price"], "months_held": mo, "ltcg": is_lt,
            "vest_fx": round(v_fx, 4), "sale_fx": round(s_fx, 4), "fx_approx": approx,
            "gain_per_share_inr": round(gps), "tax_per_share_inr": round(tps, 2),
            "ltcg_on": _add_months(vd, 24).isoformat(),   # date this lot becomes LTCG
        })
    return out


def select(lots, sell_shares, order):
    """order: sorted list of lots; take shares from the front until sell_shares filled."""
    remaining = sell_shares
    picks, gain, tax = [], 0.0, 0.0
    for lot in order:
        if remaining <= 0:
            break
        take = min(lot["shares"], remaining)
        g = take * lot["gain_per_share_inr"]
        t = take * lot["tax_per_share_inr"]
        picks.append({**lot, "shares_sold": round(take, 2), "gain_inr": round(g), "tax_inr": round(t)})
        gain += g
        tax += t
        remaining -= take
    return picks, gain, tax, remaining


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", nargs="?")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    cfg = json.loads(open(a.config).read() if a.config else sys.stdin.read())

    fx, cur = cfg["fx"], cfg["current_price"]
    as_of = _d(cfg.get("as_of", dt.date.today().isoformat()))
    ltcg, stcg = cfg.get("ltcg_rate", 0.1495), cfg.get("stcg_rate", 0.35)
    lots = enrich(cfg["lots"], cur, fx, as_of, ltcg, stcg, cfg.get("sale_fx"))
    total_sh = sum(l["shares"] for l in lots)
    sell = min(cfg["sell_shares"], total_sh)

    # OPTIMAL: lowest tax-per-share first (keep the high-gain lots)
    opt_order = sorted(lots, key=lambda l: (l["tax_per_share_inr"], -l["months_held"]))
    opt_picks, opt_gain, opt_tax, short = select(lots, sell, opt_order)
    # FIFO baseline: oldest vest first
    fifo_order = sorted(lots, key=lambda l: l["vest_date"])
    _, _, fifo_tax, _ = select(lots, sell, fifo_order)

    stcg_selected = [p for p in opt_picks if not p["ltcg"]]
    ltcg_shares_available = sum(l["shares"] for l in lots if l["ltcg"])
    can_fill_from_ltcg = ltcg_shares_available >= sell - 1e-6
    fx_approx_lots = [l["id"] for l in lots if l["fx_approx"]]
    result = {
        "sell_shares": round(sell, 2),
        "ltcg_shares_available": round(ltcg_shares_available, 2),
        "can_fill_target_from_ltcg_only": can_fill_from_ltcg,
        # Rule 115 provenance -- callers MUST surface this.
        # NOTE: caller must state WHICH rate source fed vest_fx/sale_fx (bundled RBI reference
        # rates are a proxy for SBI TTBR -- see references/tax_rates.md). This field describes
        # the METHOD only, never the source.
        "fx_method": "component-wise (Rule 115: each leg at its own preceding month-end rate)"
                     if not fx_approx_lots else "SINGLE-RATE FALLBACK -- estimate only, not a tax figure",
        "fx_approx_lots": fx_approx_lots,
        "fx_warning": (
            "Lots {} lack vest_fx (and/or sale_fx is absent), so a single blended rate was used. "
            "This UNDERSTATES the taxable gain -- under Rule 115 the rupee cost basis is locked at "
            "the vest-month rate, so rupee depreciation is itself taxable (typically 30-40% "
            "higher tax). Supply per-lot vest_fx + sale_fx before quoting any tax number."
        ).format(", ".join(fx_approx_lots)) if fx_approx_lots else None,
        "optimal": {
            "lots": [{"id": p["id"], "vest_date": p["vest_date"], "shares_sold": p["shares_sold"],
                      "ltcg": p["ltcg"], "gain_inr": p["gain_inr"], "tax_inr": p["tax_inr"]}
                     for p in opt_picks],
            "total_gain_inr": round(opt_gain), "total_tax_inr": round(opt_tax),
        },
        "fifo_total_tax_inr": round(fifo_tax),
        "saving_vs_fifo_inr": round(fifo_tax - opt_tax),
        "kept_lots": [{"id": l["id"], "vest_date": l["vest_date"],
                       "shares": round(l["shares"] - sum(p["shares_sold"] for p in opt_picks if p["id"] == l["id"]), 2),
                       "gain_per_share_inr": l["gain_per_share_inr"]}
                      for l in lots
                      if l["shares"] - sum(p["shares_sold"] for p in opt_picks if p["id"] == l["id"]) > 0.001],
        "stcg_lots_selected": [{"id": p["id"], "ltcg_on": next(x["ltcg_on"] for x in lots if x["id"] == p["id"]),
                                "extra_tax_vs_ltcg_inr": round(p["gain_inr"] * (stcg - ltcg))}
                               for p in stcg_selected],
        "unfilled_shares": round(short, 2),
    }

    if a.json:
        print(json.dumps(result, indent=2))
        return

    print(f"Sell {sell:g} of {total_sh:g} shares — minimum-tax lot selection (specific-ID):\n")
    print(f"{'Lot':<8}{'Vest':<12}{'Sold':>8}{'  Type':<8}{'Gain':>14}{'Tax':>14}")
    for p in opt_picks:
        print(f"{p['id']:<8}{p['vest_date']:<12}{p['shares_sold']:>8g}{'  LTCG' if p['ltcg'] else '  STCG':<8}"
              f"{cr(p['gain_inr']):>14}{cr(p['tax_inr']):>14}")
    print(f"{'TOTAL':<8}{'':<12}{sell:>8g}{'':<8}{cr(opt_gain):>14}{cr(opt_tax):>14}")
    print(f"\nvs selling oldest-first (FIFO): {cr(fifo_tax)}  ->  specific-ID saves {cr(result['saving_vs_fifo_inr'])}")
    if result["kept_lots"]:
        print("Keep (highest embedded gain, tax deferred): " +
              ", ".join(f"{k['id']} ({k['shares']:g} sh)" for k in result["kept_lots"]))
    if result["stcg_lots_selected"]:
        print("\n⚠ Short-term lots selected (slab-rate). Consider deferring past 24 months:")
        for s in result["stcg_lots_selected"]:
            print(f"  {s['id']}: becomes LTCG on {s['ltcg_on']} — waiting saves ~{cr(s['extra_tax_vs_ltcg_inr'])}")
        if can_fill_from_ltcg:
            print(f"  → You have {ltcg_shares_available:g} long-term shares — enough to hit this target with "
                  f"ZERO short-term gain. The pick above dips into a short-term lot only because its per-share "
                  f"tax was marginally lower this year; selling long-term lots only avoids all slab-rate tax. Your call.")
    if result["unfilled_shares"] > 0.01:
        print(f"\nNote: only {sell - result['unfilled_shares']:g} shares available; {result['unfilled_shares']:g} short.")
    print("\nDecision-support only — confirm lot treatment and rates with your CA. Tell your broker to use "
          "SPECIFIC-LOT identification (not FIFO/average) when you place these sales.")


if __name__ == "__main__":
    main()
