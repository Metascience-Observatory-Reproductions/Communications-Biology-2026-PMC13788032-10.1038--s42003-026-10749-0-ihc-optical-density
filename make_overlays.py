"""Compare the Source Data values with Fig. 5d-f and Supplementary Fig. 7d, e.

The article is CC BY-NC-ND 4.0, so no image containing the published figure is committed.
This script writes:
  overlays/figure_5_replot.png   sheets 5d, 5e, 5f replotted from the Source Data file
  overlays/figure_S7_replot.png  sheets s7d, s7e replotted from the Source Data file
and, only if sources/dl/10.1038--s42003-026-10749-0.pdf is present (not committed):
  sources/overlays_local/figure_5_overlay.png  the file's values drawn on the published Fig. 5d-f

Axis calibration of the published Fig. 5 image (the embedded 1450 x 2281 px image on PDF page 9)
uses the figure's own tick marks, measured in pixels:
  Fig. 5d y axis: tick "0" at row 1584.5, tick "25,000" at row 1116.5
  Fig. 5e, 5f y axis: tick "0" at row 2138.5, tick "20,000" at row 1777
  Fig. 5e x axis: tick "0" at column 193.5, tick "10,000" at column 556
  Fig. 5f x axis: tick "0" at column 938.5, tick "12,000" at column 1269.5
"""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
HIF, CRMP = "Integrated_Optical_Density_of_HIF1a", "Integrated_Optical_Density_of_CRMP4"
PAIRS = ["PBR1/4", "PBR2/4", "PBR3/4", "PBR2/3"]
GROUP_COLOURS = {"WT": "#e8d52a", "DB": "#5fd0e0", "TET": "#e2a0e8", "Other": "#7fd17f"}

vals = defaultdict(list)
grp = defaultdict(list)
for r in csv.DictReader(open(HERE / "PMC13788032-ihc-optical-density.csv", encoding="utf-8")):
    vals[(r["sheet"], r["column"])].append(float(r["value"]))
    grp[(r["sheet"], r["column"])].append(r["group"])
reproduced = defaultdict(list)
for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")):
    # replay.py exits non-zero on any mismatch; a cell is drawn red only if its diff is within
    # the printed rounding (1 decimal for 5d, 2 for the other sheets; s7d is compared to 15 digits)
    tol = 0.05 if r["sheet"] == "5d" else (0.005 if r["sheet"] != "s7d" else 1e-12 * max(1, abs(float(r["published"]))))
    reproduced[(r["sheet"], r["column"])].append(abs(float(r["published"]) - float(r["generated"])) <= tol + 1e-9)
fc = {r["panel"]: r for r in csv.DictReader(open(HERE / "figure_comparison.csv", encoding="utf-8"))}
(HERE / "overlays").mkdir(exist_ok=True)


def strip(ax, sheet, cols, ylim, title):
    rng = np.random.RandomState(0)   # horizontal spread of the dots only (display)
    for j, c in enumerate(cols):
        v = np.array(vals[(sheet, c)])
        ok = np.array(reproduced[(sheet, c)])
        x = j + rng.uniform(-0.3, 0.3, len(v))
        ax.scatter(x[ok], v[ok], s=7, c="red", lw=0, label="reproduced by the generator" if j == 0 else None)
        ax.scatter(x[~ok], v[~ok], s=7, c="blue", lw=0, label="not reproduced" if j == 0 and (~ok).any() else None)
    ax.set_xticks(range(len(cols)))
    ax.set_xticklabels([c.replace(" ", "\n") for c in cols], fontsize=7)
    ax.set_ylim(*ylim)
    ax.set_ylabel("Integrated Optical Density of CRMP4\n(Source Data sheet %s)" % sheet, fontsize=8)
    ax.set_title(title, fontsize=8)
    ax.legend(fontsize=7, loc="upper left")


def scatter(ax, sheet, panel):
    h, c = np.array(vals[(sheet, HIF)]), np.array(vals[(sheet, CRMP)])
    ok = np.array(reproduced[(sheet, HIF)]) & np.array(reproduced[(sheet, CRMP)])
    ax.scatter(h[ok], c[ok], s=10, c="red", lw=0, label=f"both cells reproduced ({ok.sum()} of {len(h)})")
    if (~ok).any():
        ax.scatter(h[~ok], c[~ok], s=10, c="blue", lw=0, label="not reproduced")
    r = fc[panel]
    ax.set_xlabel(f"HIF1a IOD in the file\n(published axis: {r['figure_x_axis']})", fontsize=8)
    ax.set_ylabel(f"CRMP4 IOD in the file\n(published axis: {r['figure_y_axis']})", fontsize=8)
    printed = r["printed_in_figure"]
    printed = "figure prints no R" if printed == "none" else f"figure prints R = {printed}"
    ax.set_title(f"{panel}, replotted from sheet {sheet}\nfile r = {r['recomputed_from_file']}; {printed}", fontsize=8)
    ax.legend(fontsize=7, loc="upper left")


# ---- committed replots ---------------------------------------------------------------
fig = plt.figure(figsize=(11, 8.5))
ax = fig.add_subplot(2, 1, 1)
cols5d = [f"{s} {p}" for p in PAIRS for s in ("Negative", "Positive")]
rho = ", ".join(f"{p} {fc['Fig. 5d ' + p]['recomputed_from_file']} (figure {fc['Fig. 5d ' + p]['printed_in_figure']})" for p in PAIRS)
strip(ax, "5d", cols5d, (0, 27000),
      f"Fig. 5d replotted from Source Data sheet 5d: 800 of 800 values reproduced by RandomState(123).normal\n"
      f"Spearman rho of status with value, file (figure): {rho}")
scatter(fig.add_subplot(2, 2, 3), "5e", "Fig. 5e (WT)")
scatter(fig.add_subplot(2, 2, 4), "5f", "Fig. 5f (Other)")
fig.tight_layout()
fig.savefig(HERE / "overlays" / "figure_5_replot.png", dpi=110)
plt.close(fig)

fig = plt.figure(figsize=(11, 4.5))
scatter(fig.add_subplot(1, 2, 1), "s7d", "Supplementary Fig. 7d (DB)")
scatter(fig.add_subplot(1, 2, 2), "s7e", "Supplementary Fig. 7e (TET)")
fig.tight_layout()
fig.savefig(HERE / "overlays" / "figure_S7_replot.png", dpi=110)
plt.close(fig)
print("wrote overlays/figure_5_replot.png, overlays/figure_S7_replot.png")

# ---- local overlay on the published figure (not committed: CC BY-NC-ND) ---------------
pdf = HERE / "sources" / "dl" / "10.1038--s42003-026-10749-0.pdf"
if pdf.exists():
    import fitz  # PyMuPDF

    doc = fitz.open(pdf)
    page = doc[8]
    xref = page.get_image_info(xrefs=True)[0]["xref"]
    pix = fitz.Pixmap(doc, xref)
    if pix.n >= 4:
        pix = fitz.Pixmap(fitz.csRGB, pix)
    img = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 3)
    crop = (slice(1000, 2281), slice(0, 1450))

    def y5d(v):
        return 1584.5 + (1116.5 - 1584.5) * v / 25000

    def y5ef(v):
        return 2138.5 + (1777 - 2138.5) * v / 20000

    # Measure each published violin half: its vertical extent and its widest row (the rows
    # within 1 px of the maximum width, averaged), in the figure's y units.
    rgb = img.astype(int)
    coloured = (rgb.sum(2) < 700) & ~((np.abs(rgb[..., 0] - rgb[..., 1]) < 15) & (np.abs(rgb[..., 1] - rgb[..., 2]) < 15))
    half_cols = {"Negative PBR1/4": (194, 288), "Positive PBR1/4": (288, 383), "Negative PBR2/4": (450, 548),
                 "Positive PBR2/4": (548, 645), "Negative PBR3/4": (710, 808), "Positive PBR3/4": (808, 905),
                 "Negative PBR2/3": (970, 1069), "Positive PBR2/3": (1069, 1165)}

    def val5d(y):
        return (1584.5 - y) / (1584.5 - 1116.5) * 25000

    with open(HERE / "figure_5d_violins.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["column", "violin_bottom", "violin_top", "violin_widest"])
        for c, (x0, x1) in half_cols.items():
            sub = coloured[1060:1580, x0:x1]
            rows = np.nonzero(sub.any(1))[0] + 1060
            width = sub.sum(1)
            widest = np.nonzero(width >= width.max() - 1)[0].mean() + 1060
            w.writerow([c, round(val5d(rows.max())), round(val5d(rows.min())), round(val5d(widest))])
    print("wrote figure_5d_violins.csv (violin extents measured from the published Fig. 5d)")

    fig, axes = plt.subplots(1, 2, figsize=(16, 7.5))
    for k, ax in enumerate(axes):
        ax.imshow(img[crop], extent=(0, 1450, 2281, 1000))
        ax.set_axis_off()
    ax = axes[1]
    for c, (x0, x1) in half_cols.items():
        for v in vals[("5d", c)]:
            ax.plot([x0, x1], [y5d(v)] * 2, color="red", lw=0.4, alpha=0.6)
    for sheet, (x0, x10, xmax) in {"5e": (193.5, 556, 10000), "5f": (938.5, 1269.5, 12000)}.items():
        h, c = np.array(vals[(sheet, HIF)]), np.array(vals[(sheet, CRMP)])
        ax.scatter(x0 + (x10 - x0) * h / xmax, y5ef(c), s=6, c="red", lw=0)
    ax.set_title("Fig. 5d-f with the Source Data values (red) drawn in the figure's own axis units; "
                 "5d: dashes at each value; 5e, 5f: all 400 file points fall at the origin", fontsize=8)
    axes[0].set_title("Fig. 5d-f as published", fontsize=8)
    out = HERE / "sources" / "overlays_local"
    out.mkdir(exist_ok=True)
    fig.tight_layout()
    fig.savefig(out / "figure_5_overlay.png", dpi=90)
    plt.close(fig)
    print("wrote sources/overlays_local/figure_5_overlay.png (local only)")
