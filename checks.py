"""Consistency checks on the transcribed IHC sheets that need no random-number generator.

Reads PMC13788032-ihc-optical-density.csv, prints numbered observations, and writes
figure_comparison.csv (the file's values against what Fig. 5d-f and Supplementary
Fig. 7d, e print).
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
HIF, CRMP = "Integrated_Optical_Density_of_HIF1a", "Integrated_Optical_Density_of_CRMP4"
PAIRS = ["PBR1/4", "PBR2/4", "PBR3/4", "PBR2/3"]

cols = defaultdict(list)
raw = defaultdict(list)
groups = []
for r in csv.DictReader(open(HERE / "PMC13788032-ihc-optical-density.csv", encoding="utf-8")):
    cols[(r["sheet"], r["column"])].append(float(r["value"]))
    raw[r["sheet"]].append(r["value"])
    if r["sheet"] == "5d" and r["column"] == "Negative PBR1/4":
        groups.append(r["group"])
cols = {k: np.array(v) for k, v in cols.items()}

# What the published figures print, read off the article PDF (Fig. 5, page 9) and the
# Supplementary Information PDF (Supplementary Fig. 7, page 11).
FIG_R_5D = {"PBR1/4": 0.522, "PBR2/4": 0.374, "PBR3/4": 0.662, "PBR2/3": 0.305}   # Spearman, "P < 0.001"
FIG_LEGEND_N = {"WT": 33, "DB": 15, "TET": 22, "Other": 30}                        # Fig. 5d legend
FIG_SCATTER = {   # panel: (sheet, printed R or None, x-axis labelled range, y-axis labelled range)
    "Fig. 5e (WT)": ("5e", 0.385, (0, 10000), (0, 20000)),
    "Fig. 5f (Other)": ("5f", 0.427, (0, 12000), (0, 20000)),
    "Supplementary Fig. 7d (DB)": ("s7d", None, (0, 6000), (0, 25000)),
    "Supplementary Fig. 7e (TET)": ("s7e", None, (0, 10000), (0, 25000)),
}

n = 0


def obs(text):
    global n
    n += 1
    print(f"{n}. {text}")


# 1. Group labels of sheet 5d
cnt = Counter(groups)
order = "".join(g[0] for g in groups)
obs(f"Sheet 5d has {len(groups)} rows, labelled WT {cnt['WT']}, DB {cnt['DB']}, TET {cnt['TET']}, "
    f"Other {cnt['Other']} in that order (rows sorted by group: {order == ''.join(sorted(order, key='WDTO'.index))}); "
    f"the Fig. 5d legend gives N = {FIG_LEGEND_N}. Every row has a value in all eight "
    f"Negative/Positive columns: {all(len(cols[('5d', s + ' ' + p)]) == 100 for p in PAIRS for s in ('Negative', 'Positive'))}.")

# 2. Means and SDs of the 5d columns
parts = []
for p in PAIRS:
    for s in ("Negative", "Positive"):
        v = cols[("5d", f"{s} {p}")]
        parts.append(f"{s} {p} {v.mean():.0f} ({v.std(ddof=1):.0f})")
obs("Sheet 5d column means (SD): " + "; ".join(parts) + ".")

# 3. Spearman correlation of status (Negative 0, Positive 1) with CRMP4 IOD, per PBR pair
rows5d = []
for p in PAIRS:
    neg, pos = cols[("5d", f"Negative {p}")], cols[("5d", f"Positive {p}")]
    rho, pv = stats.spearmanr(np.r_[np.zeros(100), np.ones(100)], np.r_[neg, pos])
    rows5d.append((p, rho, pv, neg, pos))
obs("Spearman correlation of interaction status with the 5d values (200 values per pair): "
    + "; ".join(f"{p} rho = {rho:.3f} (p = {pv:.1e}; Fig. 5d prints R = {FIG_R_5D[p]})" for p, rho, pv, _, _ in rows5d) + ".")

# 4. Pearson correlations in the scatter sheets
fig_rows = []
for p, rho, pv, neg, pos in rows5d:
    fig_rows.append({"panel": f"Fig. 5d {p}", "sheet": "5d", "file_values": 200,
                     "statistic": "Spearman R", "printed_in_figure": FIG_R_5D[p], "recomputed_from_file": f"{rho:.3f}",
                     "file_x_range": "", "figure_x_axis": "",
                     "file_y_range": f"{min(neg.min(), pos.min()):.1f} to {max(neg.max(), pos.max()):.1f}",
                     "figure_y_axis": "0 to 25,000"})
parts = []
for panel, (sh, R, xr, yr) in FIG_SCATTER.items():
    h, c = cols[(sh, HIF)], cols[(sh, CRMP)]
    r, pv = stats.pearsonr(h, c)
    parts.append(f"{panel} sheet {sh}: n = {len(h)}, r = {r:.3f}, p = {pv:.2g}"
                 + (f" (figure prints R = {R}, P < 0.001)" if R else " (figure prints no R; text: \"no correlation\")"))
    fig_rows.append({"panel": panel, "sheet": sh, "file_values": 2 * len(h), "statistic": "Pearson R",
                     "printed_in_figure": R if R else "none", "recomputed_from_file": f"{r:.3f}",
                     "file_x_range": f"{h.min():.2f} to {h.max():.2f}", "figure_x_axis": f"{xr[0]:,} to {xr[1]:,}",
                     "file_y_range": f"{c.min():.2f} to {c.max():.2f}", "figure_y_axis": f"{yr[0]:,} to {yr[1]:,}"})
obs("Pearson correlation of HIF1a with CRMP4 in each scatter sheet: " + "; ".join(parts) + ".")

# 5. Value ranges against the plotted axes
obs("Ranges: " + "; ".join(f"{r['panel']}: file HIF1a {r['file_x_range']}, CRMP4 {r['file_y_range']}; "
                            f"figure axes x {r['figure_x_axis']}, y {r['figure_y_axis']}"
                            for r in fig_rows[4:]) + ". Every file value is below 81, while the axes "
    "of these panels run to thousands.")

# 6. Values held at round bounds
h5e = cols[("5e", HIF)]
h5f, c5f = cols[("5f", HIF)], cols[("5f", CRMP)]
hd, cd = cols[("s7d", HIF)], cols[("s7d", CRMP)]
obs(f"Values at round bounds: 5e HIF1a min {h5e.min()} (cells equal to 0.5: {(h5e == 0.5).sum()}); "
    f"5f HIF1a min {h5f.min()} max {h5f.max()} (cells at 20 or 80: {((h5f == 20) | (h5f == 80)).sum()}); "
    f"5f CRMP4 max {c5f.max()} (cells at 60: {(c5f == 60).sum()}); s7d HIF1a cells at 20 or 80: "
    f"{((hd == 20) | (hd == 80)).sum()}, s7d CRMP4 cells at 20 or 80: {((cd == 20) | (cd == 80)).sum()}.")

# 7. Negative integrated optical densities
obs(f"Sheet 5f CRMP4 has {(c5f < 0).sum()} negative integrated optical densities (lowest {c5f.min()}); "
    f"no other IHC sheet has a negative value: {all((v >= 0).all() for (s, _), v in cols.items() if s != '5f')}.")

# 8. Shared standardised values between 5e and s7d (same seed in the replay)
z5e = (h5e - 10) / 4
zd = (hd[:180] - 50) / 12
free = (h5e != 0.5) & (hd[:180] != 20) & (hd[:180] != 80)
agree = np.abs(z5e - zd) <= 0.005 / 4 + 1e-12
obs(f"Sheet 5e HIF1a (WT, 180 cells) and the first 180 cells of s7d HIF1a (DB) are the same numbers "
    f"on another scale: (5e - 10)/4 equals (s7d - 50)/12 to within 5e's rounding in {agree[free].sum()} of "
    f"{free.sum()} rows not held at a bound (Pearson r = {np.corrcoef(z5e[free], zd[free])[0, 1]:.6f}).")

# 9. Stored precision
digits = {sh: Counter(len(v.split(".")[1]) if "." in v else 0 for v in vals).most_common(3) for sh, vals in raw.items()}
obs(f"Decimals stored per sheet (count of cells by number of decimals, top 3): {digits}. Sheet s7d is "
    f"stored with 15 significant digits (12-13 decimals); the others with at most 1 or 2 decimals.")

# 10. The 5d columns against the violin halves measured from the published Fig. 5d
vpath = HERE / "figure_5d_violins.csv"
if vpath.exists():
    parts = []
    for r in csv.DictReader(open(vpath, encoding="utf-8")):
        v = cols[("5d", r["column"])]
        lo, hi = float(r["violin_bottom"]), float(r["violin_top"])
        out_n = int(((v < lo) | (v > hi)).sum())
        g = np.linspace(0, 25000, 2501)
        mode = g[np.argmax(stats.gaussian_kde(v)(g))]
        parts.append(f"{r['column']}: violin {r['violin_bottom']}-{r['violin_top']}, widest at {r['violin_widest']}; "
                     f"file {v.min():.0f}-{v.max():.0f} ({out_n} of 100 outside the violin), median {np.median(v):.0f}, "
                     f"density peak {mode:.0f}")
        for fr in fig_rows:
            if fr["panel"] == "Fig. 5d " + r["column"].split()[1]:
                fr.setdefault("violins", []).append(f"{r['column'].split()[0]} {out_n} of 100 outside, "
                                                    f"peak {r['violin_widest']} vs file {mode:.0f}")
    obs("Fig. 5d violin halves measured from the published image (figure units) against the sheet 5d columns: "
        + "; ".join(parts) + ".")
    for fr in fig_rows:
        fr["fig_5d_violins"] = "; ".join(fr.pop("violins", []))

with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(fig_rows[0]))
    w.writeheader()
    w.writerows(fig_rows)
print("\nwrote figure_comparison.csv")
