"""Transcribe the five IHC sheets of the Source Data workbook into one long CSV.

Usage: python transcribe.py <path to 42003_2026_10749_MOESM3_ESM.xlsx>

Writes PMC13788032-ihc-optical-density.csv: one row per cell, with the sheet, the Excel
cell, the 5d group label, the column header as printed in the workbook, and the value as
stored in the workbook (Python repr of the stored double). The workbook itself is not in
this repository; download it from the article page (see README, "How to reproduce").
"""
import csv
import sys
from pathlib import Path

import openpyxl
from openpyxl.utils import get_column_letter

SHEETS = ["5d", "5e", "5f", "s7d", "s7e"]
OUT = Path(__file__).resolve().parent / "PMC13788032-ihc-optical-density.csv"

wb = openpyxl.load_workbook(sys.argv[1])
rows = []
for sh in SHEETS:
    ws = wb[sh]
    header = [c.value for c in ws[1]]
    first_value_col = 2 if sh == "5d" else 0      # 5d: column A is the y-axis label, B the group
    for r in range(2, ws.max_row + 1):
        group = ws.cell(r, 2).value if sh == "5d" else ""
        for c in range(first_value_col, len(header)):
            v = ws.cell(r, c + 1).value
            if v is None:
                continue
            rows.append({"sheet": sh, "cell": f"{get_column_letter(c + 1)}{r}", "excel_row": r,
                         "group": group, "column": header[c], "value": repr(float(v))})
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(f"{len(rows)} cells written to {OUT.name}")
