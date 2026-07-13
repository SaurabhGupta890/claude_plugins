#!/usr/bin/env python3
"""
portfolio_metrics.py -- the risk-adjusted-return engine behind Phase 3 Section 3 (peer table)
and the consequence chart's metrics panels. Computes the numbers so the model never has to do
XIRR / Sharpe by hand at runtime (that was the biggest correctness risk in the deliverable).

For each name it returns: XIRR (from vest dates), CAGR, annualised volatility, Sharpe, max
drawdown (over the supplied history), and the worst-case rupee loss on the user's position size.

Input: a JSON config (file path or stdin). Two ways to feed price history per name:
  - "monthly": [p0, p1, ...]        # a monthly close series you already have, OR
  - "history_csv": "path.csv"        # a date,close CSV, if you happen to have a price series
If neither is present the name is returned with status "NO_HISTORY" (never fatal) so the caller
can flag it rather than fail the whole table.

  {
    "risk_free": 0.045,
    "fx": 94.6,
    "as_of": "2026-07-08",
    "names": [
      {
        "ticker": "AMZN",
        "position_value_inr": 67120000,          # for worst-case loss
        "vests": [{"date":"2020-08-15","shares":520,"price":155},
                  {"date":"2021-02-15","shares":470,"price":165}],
        "current_price": 240.27,
        "monthly": [168, 186, 150, ... ]          # or "history_csv": "amzn.csv"
      },
      { "ticker": "MSFT", "position_value_inr": 67120000, "monthly": [...] }
    ]
  }

Usage:
  python3 portfolio_metrics.py cfg.json                 # pretty table + JSON
  python3 portfolio_metrics.py cfg.json --json           # JSON only (feed the docx builder)
  cat cfg.json | python3 portfolio_metrics.py

XIRR note: cashflows are each vest as an outflow at its vest-date value and one terminal inflow
at today's value. If "vests" is absent, XIRR falls back to the series CAGR.
"""

import argparse
import csv
import datetime as dt
import json
import sys


# ---------- series metrics ----------
def _returns(series):
    return [series[i] / series[i - 1] - 1 for i in range(1, len(series)) if series[i - 1] > 0]


def cagr(series, periods_per_year=12):
    n = len(series) - 1
    if n <= 0 or series[0] <= 0:
        return 0.0
    return (series[-1] / series[0]) ** (periods_per_year / n) - 1


def volatility(series, periods_per_year=12):
    r = _returns(series)
    if len(r) < 2:
        return 0.0
    m = sum(r) / len(r)
    var = sum((x - m) ** 2 for x in r) / (len(r) - 1)
    return (var ** 0.5) * (periods_per_year ** 0.5)


def sharpe(series, rf, periods_per_year=12):
    r = _returns(series)
    if len(r) < 2:
        return 0.0
    ann = (sum(r) / len(r)) * periods_per_year
    v = volatility(series, periods_per_year)
    return (ann - rf) / v if v else 0.0


def max_drawdown(series):
    peak = series[0]
    worst = 0.0
    for v in series:
        peak = max(peak, v)
        worst = min(worst, v / peak - 1)
    return worst


# ---------- XIRR ----------
def _xnpv(rate, cfs):
    t0 = cfs[0][0]
    return sum(cf / (1 + rate) ** ((t - t0).days / 365.0) for t, cf in cfs)


def xirr(cfs, guess=0.15):
    """cfs: list of (date, amount). Newton with bisection fallback."""
    if len(cfs) < 2:
        return None
    cfs = sorted(cfs, key=lambda x: x[0])
    rate = guess
    for _ in range(100):
        f = _xnpv(rate, cfs)
        d = (_xnpv(rate + 1e-5, cfs) - f) / 1e-5
        if abs(d) < 1e-12:
            break
        step = f / d
        rate -= step
        if rate <= -0.9999:
            rate = -0.9999
        if abs(step) < 1e-8:
            return rate
    # bisection fallback over a wide bracket
    lo, hi = -0.9999, 10.0
    flo = _xnpv(lo, cfs)
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = _xnpv(mid, cfs)
        if abs(fm) < 1e-6:
            return mid
        if (flo < 0) != (fm < 0):
            hi = mid
        else:
            lo, flo = mid, fm
    return rate


def _parse_date(s):
    return dt.datetime.strptime(s[:10], "%Y-%m-%d").date()


def name_metrics(name, rf, as_of):
    """Two modes:
    - SERIES mode: if a `monthly` series (or `history_csv`) is given, compute everything from it.
    - STATS mode (default now that there is no bundled price feed): feed the published stats you
      pulled via WebFetch/WebSearch — `worst_dd_pct`, `volatility_pct`, and optionally `return_pct`
      (annualised) — plus `vests` + `current_price` for an exact XIRR. The script computes Sharpe
      and worst-case rupee loss from those. No price history required.
    """
    ticker = name.get("ticker", "?")
    series = name.get("monthly")
    if not series and name.get("history_csv"):
        try:
            rows = list(csv.DictReader(open(name["history_csv"])))
            series = [float(r["close"]) for r in rows if r.get("close")]
        except Exception:
            series = None
    out = {"ticker": ticker, "status": "OK"}
    vests = name.get("vests")
    cur = name.get("current_price")
    pos = name.get("position_value_inr")

    def _xirr_from_vests():
        if vests and cur:
            as_of_d = _parse_date(as_of)
            cfs = [(_parse_date(v["date"]), -v["shares"] * v["price"]) for v in vests]
            cfs.append((as_of_d, sum(v["shares"] for v in vests) * cur))
            x = xirr(cfs)
            return round(x * 100, 1) if x is not None else None
        return None

    # ---- SERIES mode (unchanged) ----
    if series and len(series) >= 3:
        out["cagr"] = round(cagr(series) * 100, 1)
        out["volatility_pct"] = round(volatility(series) * 100, 0)
        out["sharpe"] = round(sharpe(series, rf), 2)
        mdd = max_drawdown(series)
        out["max_drawdown_pct"] = round(mdd * 100, 0)
        xv = _xirr_from_vests()
        out["xirr_pct"] = xv if xv is not None else out["cagr"]
        if pos:
            out["worst_case_loss_inr"] = round(pos * abs(mdd))
        return out

    # ---- STATS mode (web-fetched published figures) ----
    wdd = name.get("worst_dd_pct")          # e.g. -56  (worst peak-to-trough %)
    vol = name.get("volatility_pct")        # e.g. 36   (annualised vol %)
    ret = name.get("return_pct")            # e.g. 13.2 (annualised return, if you have it)
    xv = _xirr_from_vests()
    if ret is None:
        ret = xv
    if wdd is None and vol is None and ret is None:
        out["status"] = "NO_STATS"          # flag, don't fail the table
        return out
    if wdd is not None:
        out["max_drawdown_pct"] = round(float(wdd), 0)
        if pos:
            out["worst_case_loss_inr"] = round(pos * abs(float(wdd)) / 100)
    out["xirr_pct"] = xv if xv is not None else (round(float(ret), 1) if ret is not None else None)
    if vol is not None:
        out["volatility_pct"] = round(float(vol), 0)
        r = out.get("xirr_pct") if out.get("xirr_pct") is not None else ret
        if r is not None and float(vol) != 0:
            out["sharpe"] = round((r / 100 - rf) / (float(vol) / 100), 2)
    return out


def fmt_inr(x):
    if x is None:
        return "—"
    if abs(x) >= 1e7:
        return f"Rs {x/1e7:.2f} Cr"
    if abs(x) >= 1e5:
        return f"Rs {x/1e5:.1f} L"
    return f"Rs {x:,.0f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", nargs="?")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    cfg = json.loads(open(args.config).read() if args.config else sys.stdin.read())
    rf = cfg.get("risk_free", 0.045)
    as_of = cfg.get("as_of", dt.date.today().isoformat())

    results = [name_metrics(n, rf, as_of) for n in cfg["names"]]

    if args.json:
        print(json.dumps({"as_of": as_of, "risk_free": rf, "names": results}, indent=2))
        return

    rows = [r for r in results if r["status"] == "OK"]
    print(f"{'Metric':<34}" + "".join(f"{r['ticker']:>12}" for r in rows))
    def line(label, key, suf=""):
        print(f"{label:<34}" + "".join(f"{str(r.get(key,'—'))+suf:>12}" for r in rows))
    line("XIRR (from vest dates) %", "xirr_pct")
    line("Worst drop (max drawdown) %", "max_drawdown_pct")
    line("Sharpe ratio", "sharpe")
    line("Annualised volatility %", "volatility_pct")
    print(f"{'Worst-case loss on position':<34}" + "".join(f"{fmt_inr(r.get('worst_case_loss_inr')):>12}" for r in rows))
    skipped = [r["ticker"] for r in results if r["status"] != "OK"]
    if skipped:
        print("\nNo history (flag, don't fail):", ", ".join(skipped))
    print("\n" + json.dumps({"names": results}))


if __name__ == "__main__":
    main()
