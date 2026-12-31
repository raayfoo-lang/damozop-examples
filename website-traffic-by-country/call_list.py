"""Turns the tool's result into a call list: busiest websites first, mostly local audience only.
Usage: python3 call_list.py result.json [minimum visits] [minimum share in %]"""
import json
import sys

rows = json.load(open(sys.argv[1]))
min_visits = int(sys.argv[2]) if len(sys.argv) > 2 else 0
min_share = float(sys.argv[3]) if len(sys.argv) > 3 else 0
keep = [r for r in rows if r["monthlyVisits"] >= min_visits and (r["countrySharePercent"] or 0) >= min_share]
for r in sorted(keep, key=lambda r: -r["monthlyVisits"]):
    high = f'{r["monthlyVisitsHigh"]:,}' if r["monthlyVisitsHigh"] else "more"
    print(f'{r["domain"]:<28}{r["monthlyVisits"]:>12,}   ({r["monthlyVisitsLow"]:,} to {high})   {r["countrySharePercent"]}% {r["country"]}')
