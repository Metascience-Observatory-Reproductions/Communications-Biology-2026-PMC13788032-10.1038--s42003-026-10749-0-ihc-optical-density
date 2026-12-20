"""Print the README's two tables from compare.csv: published vs generated (first and last
cell of every column) and the blocks by seed. Run after replay.py."""
import csv
from decimal import Decimal, ROUND_DOWN
from collections import OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEC = {"5d": 1, "5e": 2, "5f": 2, "s7e": 2, "s7d": 13}
SHORT = {"Integrated_Optical_Density_of_HIF1a": "HIF1a IOD", "Integrated_Optical_Density_of_CRMP4": "CRMP4 IOD"}
# seed and first stream position of each column, as drawn in replay.py
DRAWS = {("5d", f"{s} {p}"): (123, 200 * k + (0 if s == "Negative" else 100), 100)
         for k, p in enumerate(["PBR1/4", "PBR2/4", "PBR3/4", "PBR2/3"]) for s in ("Negative", "Positive")}
for sh, seed, n in [("5e", 42, 180), ("5f", 21, 220), ("s7d", 42, 220), ("s7e", 7, 180)]:
    DRAWS[(sh, "Integrated_Optical_Density_of_HIF1a")] = (seed, 0, n)
    DRAWS[(sh, "Integrated_Optical_Density_of_CRMP4")] = (seed, n, n)

cols = OrderedDict()
for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")):
    cols.setdefault((r["sheet"], r["column"]), []).append(r)

print("<table>\n<tr><th>sheet</th><th>column</th><th>cell</th><th>published</th><th>generated (as printed)</th></tr>")
for (sh, col), rows in cols.items():
    for r in (rows[0], rows[-1]):
        g = float(r["generated"])
        if sh == "s7d":   # cut to 15 significant digits, as stored in the workbook
            d = Decimal(repr(g))
            shown = repr(float(d.quantize(Decimal(1).scaleb(d.adjusted() - 14), rounding=ROUND_DOWN)))
        else:
            shown = f"{g:.{DEC[sh]}f}"
        print(f"<tr><td>{sh}</td><td>{SHORT.get(col, col)}</td><td>{r['cell']}</td><td>{r['published']}</td><td>{shown}</td></tr>")
print("</table>\n")

print("| seed | generator | columns | cells | draws used (0-based) | where |")
print("|---|---|---|---|---|---|")
seeds = OrderedDict()
for (sh, col), (seed, start, n) in DRAWS.items():
    s = seeds.setdefault(seed, {"cols": 0, "cells": 0, "lo": start, "hi": start + n - 1, "where": OrderedDict()})
    s["cols"] += 1
    s["cells"] += len(cols[(sh, col)])
    s["lo"], s["hi"] = min(s["lo"], start), max(s["hi"], start + n - 1)
    s["where"].setdefault(sh, []).append(f"{SHORT.get(col, col)} {start}-{start + n - 1}")
for seed, s in seeds.items():
    where = "; ".join(f"sheet {sh}: " + ", ".join(v) for sh, v in s["where"].items())
    print(f"| {seed} | NumPy `RandomState.normal` | {s['cols']} | {s['cells']} | {s['lo']}-{s['hi']} | {where} |")
print(f"| **total** | | **{sum(s['cols'] for s in seeds.values())}** | **{sum(s['cells'] for s in seeds.values())}** | | |")
