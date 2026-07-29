#!/usr/bin/env python3
"""
fx_lookup.py -- resolve the Rule 115 month-end FX rate for a given date.

WHAT THIS RETURNS IS A PROXY, NOT THE STATUTORY RATE.
Rule 115 prescribes the *SBI telegraphic-transfer buying rate* (TTBR). The bundled CSVs in
references/rbi_ref_rates/ are *RBI reference rates* -- a mid-market benchmark that sits slightly
ABOVE a TT buying rate (banks buy below mid). The gap is small (roughly 0.05-0.3% of the gain)
but it is not the statutory number. Every figure derived from this script must be labelled
"RBI reference rate (proxy for SBI TTBR)" and carry the confirm-with-CA note. Never label its
output "SBI TTBR".

Rule 115 specified date for CAPITAL GAINS = last day of the month IMMEDIATELY PRECEDING the month
of transfer. So a sale on 25-Jul-2026 uses the June-2026 month-end rate. This script does that
month-shift for you: pass the transaction date, get the rate that applies to it.

Month-ends are the LAST PUBLISHED trading day of that month -- RBI does not publish on weekends or
holidays, so e.g. December 2020 resolves to 29-Dec-2020, not the 31st. Never construct a
calendar month-end yourself.

Coverage is finite (currently Jan-2015 .. Jun-2026). Outside it the script does NOT guess: it
returns found=false with a reason, and the caller must look the rate up live
(WebSearch/WebFetch) and pass it in explicitly. Silently carrying forward a stale rate is the one
failure mode this script exists to prevent.

Usage:
  python3 fx_lookup.py --date 2026-07-25                 # rate applying to a July 2026 txn
  python3 fx_lookup.py --date 2020-08-15 --currency USD  # vest-leg rate for an Aug 2020 lot
  python3 fx_lookup.py --dates 2020-08-15,2022-08-15,2026-07-25 --json
  python3 fx_lookup.py --coverage                        # what the bundled data spans
"""

import argparse
import csv
import datetime as dt
import glob
import json
import os
import sys

CURRENCIES = {"USD": "1 USD", "GBP": "1 GBP", "EUR": "1 EURO", "JPY": "100 YEN"}
# JPY is quoted per 100 units in the RBI file -- callers converting JPY must divide by 100.
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "rbi_ref_rates")
SOURCE_LABEL = "RBI reference rate (proxy for SBI TTBR -- confirm exact TTBR with your CA)"


def load(data_dir=DATA_DIR):
    """-> {currency: {(year, month): (date, rate)}} using the last published day of each month."""
    by_ccy = {c: {} for c in CURRENCIES}
    files = sorted(glob.glob(os.path.join(data_dir, "*.csv")))
    if not files:
        raise SystemExit(f"No rate CSVs found in {data_dir}")
    for path in files:
        with open(path, encoding="utf-8-sig", newline="") as fh:
            for raw in csv.DictReader(fh):
                row = {(k or "").strip(): (v.strip() if isinstance(v, str) else v)
                       for k, v in raw.items()}
                ds = row.get("Trade Date")
                if not ds:
                    continue
                try:
                    d = dt.datetime.strptime(ds, "%d-%b-%Y").date()
                except ValueError:
                    continue
                for ccy, col in CURRENCIES.items():
                    val = row.get(col)
                    try:
                        rate = float(val)
                    except (TypeError, ValueError):
                        continue
                    key = (d.year, d.month)
                    prev = by_ccy[ccy].get(key)
                    if prev is None or d > prev[0]:      # keep last published day in the month
                        by_ccy[ccy][key] = (d, rate)
    return by_ccy


def _prev_month(d):
    return (d.year - 1, 12) if d.month == 1 else (d.year, d.month - 1)


def rate_for(txn_date, ccy="USD", table=None):
    """Rule 115 rate applying to a transaction on txn_date (i.e. the PRECEDING month-end)."""
    table = table if table is not None else load()
    months = table.get(ccy)
    if not months:
        return {"found": False, "reason": f"currency {ccy} not in bundled data"}
    key = _prev_month(txn_date)
    hit = months.get(key)
    if not hit:
        span = f"{min(months)[0]}-{min(months)[1]:02d} .. {max(months)[0]}-{max(months)[1]:02d}"
        return {
            "found": False,
            "txn_date": txn_date.isoformat(),
            "needed_month": f"{key[0]}-{key[1]:02d}",
            "reason": (f"{key[0]}-{key[1]:02d} month-end is outside the bundled data ({span}). "
                       "Look the rate up live and pass it in explicitly -- do NOT carry forward "
                       "the last available rate."),
            "coverage": span,
        }
    d, rate = hit
    return {
        "found": True,
        "txn_date": txn_date.isoformat(),
        "rule115_month": f"{key[0]}-{key[1]:02d}",
        "rate_date": d.isoformat(),          # actual last published day used
        "rate": rate,
        "currency": ccy,
        "source": SOURCE_LABEL,
    }


def _d(s):
    return dt.datetime.strptime(s.strip()[:10], "%Y-%m-%d").date()


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date")
    ap.add_argument("--dates", help="comma-separated YYYY-MM-DD list")
    ap.add_argument("--currency", default="USD", choices=sorted(CURRENCIES))
    ap.add_argument("--coverage", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    table = load()

    if a.coverage:
        out = {}
        for ccy, months in table.items():
            if months:
                lo, hi = min(months), max(months)
                out[ccy] = {"months": len(months),
                            "from": f"{lo[0]}-{lo[1]:02d}",
                            "to": f"{hi[0]}-{hi[1]:02d}",
                            "latest_rate_date": months[hi][0].isoformat(),
                            "latest_rate": months[hi][1]}
        payload = {"source": SOURCE_LABEL, "coverage": out}
        print(json.dumps(payload, indent=2) if a.json else
              "\n".join(f"{c}: {v['months']} month-ends, {v['from']} .. {v['to']} "
                        f"(latest {v['latest_rate_date']} = {v['latest_rate']})"
                        for c, v in out.items()) + f"\n\nSource: {SOURCE_LABEL}")
        return

    dates = [_d(x) for x in (a.dates.split(",") if a.dates else [a.date] if a.date else [])]
    if not dates:
        ap.error("pass --date, --dates, or --coverage")

    res = [rate_for(d, a.currency, table) for d in dates]
    if a.json:
        print(json.dumps(res if len(res) > 1 else res[0], indent=2))
        return
    for r in res:
        if r["found"]:
            print(f"txn {r['txn_date']} -> Rule 115 month {r['rule115_month']} -> "
                  f"{r['rate_date']} = {r['rate']} {r['currency']}/INR")
        else:
            print(f"txn {r.get('txn_date','?')} -> NOT FOUND: {r['reason']}")
    print(f"\nSource: {SOURCE_LABEL}")


if __name__ == "__main__":
    main()
