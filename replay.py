"""Regenerate the IHC Source Data sheets 5d, 5e, 5f, s7d and s7e with NumPy's legacy
RandomState and compare every cell with the published workbook.

Reads PMC13788032-ihc-optical-density.csv (the transcribed cells), writes compare.csv
(published, generated, diff for every cell) and exits non-zero unless all 2,400 cells are
reproduced:
  - sheets 5d (1 decimal) and 5e, 5f, s7e (2 decimals): the published value equals the
    generated value rounded to the printed decimals;
  - sheet s7d (stored with 15 significant digits): the published value equals the
    generated double cut (not rounded) to 15 significant digits, which is how Excel stores
    a pasted number with more digits.
"""
import csv
import sys
from decimal import Decimal, ROUND_DOWN
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PAIRS = ["PBR1/4", "PBR2/4", "PBR3/4", "PBR2/3"]
HIF, CRMP = "Integrated_Optical_Density_of_HIF1a", "Integrated_Optical_Density_of_CRMP4"

gen = {}   # (sheet, column) -> generated values, unrounded

# Sheet 5d: seed 123, eight columns of 100 in column order (draws 0-799)
rs = np.random.RandomState(123)
for pair in PAIRS:
    gen[("5d", "Negative " + pair)] = rs.normal(8000, 2500, 100)
    gen[("5d", "Positive " + pair)] = rs.normal(14000, 2500, 100)

# Sheet 5e (WT): seed 42, HIF1a draws 0-179, CRMP4 draws 180-359
rs = np.random.RandomState(42)
hif = np.maximum(rs.normal(10, 4, 180), 0.5)
gen[("5e", HIF)] = hif
gen[("5e", CRMP)] = 7.5 + 0.25 * hif + rs.normal(0, 1.8, 180)

# Sheet 5f (Other): seed 21, HIF1a draws 0-219, CRMP4 draws 220-439
rs = np.random.RandomState(21)
hif = np.clip(rs.normal(50, 12, 220), 20, 80)
gen[("5f", HIF)] = hif
gen[("5f", CRMP)] = np.minimum(-5 + 0.55 * hif + rs.normal(0, 10, 220), 60)

# Sheet s7d (DB): seed 42, HIF1a draws 0-219, CRMP4 draws 220-439
rs = np.random.RandomState(42)
gen[("s7d", HIF)] = np.clip(rs.normal(50, 12, 220), 20, 80)
gen[("s7d", CRMP)] = np.clip(rs.normal(50, 10, 220), 20, 80)

# Sheet s7e (TET): seed 7, HIF1a draws 0-179, CRMP4 draws 180-359
rs = np.random.RandomState(7)
hif = np.maximum(rs.normal(10, 4, 180), 0.5)
gen[("s7e", HIF)] = hif
gen[("s7e", CRMP)] = 10.5 - 0.05 * hif + rs.normal(0, 3, 180)

DECIMALS = {"5d": 1, "5e": 2, "5f": 2, "s7e": 2}


def cut15(x):
    """Cut a double to 15 significant digits (toward zero), as Excel stores it."""
    d = Decimal(repr(float(x)))
    return float(d.quantize(Decimal(1).scaleb(d.adjusted() - 14), rounding=ROUND_DOWN))


def as_printed(sheet, g):
    if sheet == "s7d":
        return cut15(g)
    return round(float(g), DECIMALS[sheet])


cells = list(csv.DictReader(open(HERE / "PMC13788032-ihc-optical-density.csv", encoding="utf-8")))
counters = {}
out = []
for c in cells:
    key = (c["sheet"], c["column"])
    i = sum(1 for o in out if (o["sheet"], o["column"]) == key)    # position within the column
    g = float(gen[key][i])
    pub = float(c["value"])
    ok = abs(pub - as_printed(c["sheet"], g)) < 1e-9 * max(1.0, abs(pub))
    k = counters.setdefault(key, [0, 0])
    k[0] += ok
    k[1] += 1
    d = pub - g
    out.append({"sheet": c["sheet"], "cell": c["cell"], "group": c["group"], "column": c["column"],
                "published": c["value"], "generated": repr(g), "diff": "0" if d == 0 else f"{d:.2e}"})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for (sheet, col), (ok, n) in counters.items():
    print(f"sheet {sheet:3s} {col:36s} {ok:4d} of {n:4d}")
ok = sum(k[0] for k in counters.values())
n = sum(k[1] for k in counters.values())
print(f"\n{ok} of {n} published cells reproduced")
sys.exit(0 if ok == n == 2400 else 1)
