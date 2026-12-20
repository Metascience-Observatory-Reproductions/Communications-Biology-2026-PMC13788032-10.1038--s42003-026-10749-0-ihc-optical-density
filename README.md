# Reproducing data in "Tp53/HIF1α co-synergistically promotes CRMP4 expression via promoter-proximal interactions in colorectal cancer" with a random number generator

**Summary**

- All 2,400 values in five sheets of the paper's Source Data workbook (Supplementary Data 1) are reproduced exactly by NumPy's `RandomState.normal`. The sheets are 5d, 5e, 5f, s7d and s7e: the immunohistochemistry (IHC) integrated optical densities of CRMP4 and HIF1α behind Fig. 5d–f and Supplementary Fig. 7d, e.
- Four seeds are used: 123 (sheet 5d), 42 (5e and s7d), 21 (5f) and 7 (s7e). Each sheet is one normal stream read in column order. The HIF1α columns are `normal(10, 4)` or `normal(50, 12)`, some held at a bound. The CRMP4 columns in 5e, 5f and s7e are a straight line in the HIF1α values plus further normal draws from the same stream.
- The paper presents these values as QuPath measurements: "the histochemical positive staining of CRMP4 and HIF1α in each cell are recorded by QuPath. Integrated optical density is calculated by mean optical density x area" (Fig. 5 caption). We found no statement that any of them was simulated.
- The published panels do not plot these numbers as they stand. The scatter-plot axes run to 6,000–25,000, while every file value in those sheets is below 81. The correlation coefficients printed on Fig. 5d–f also differ from those recomputed from the file.

## Paper

Liang Chen, Yifen Shen, Zhi Zhang, Qili Chen, Xiaofan Hua, Le Zhang, Jian Ma, Yanping Hu, Hua Li, Zhigang Feng, Yihang Shen, Wei Fu. "Tp53/HIF1α co-synergistically promotes CRMP4 expression via promoter-proximal interactions in colorectal cancer." *Communications Biology* 9, 1558 (2026). DOI: [10.1038/s42003-026-10749-0](https://doi.org/10.1038/s42003-026-10749-0). Europe PMC: [PMC13788032](https://europepmc.org/article/PMC/PMC13788032).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at <https://doi.org/10.1038/s42003-026-10749-0>. Under "Supplementary information", download "Supplementary Data 1", the workbook `42003_2026_10749_MOESM3_ESM.xlsx`. The same file is listed under Supplementary files on the Europe PMC page, <https://europepmc.org/article/PMC/PMC13788032>. The values are in these sheets:
   - sheet `5d`: cells C2:J101, the eight columns `Negative PBR1/4` to `Positive PBR2/3`, 100 rows each (the group labels are in column B);
   - sheets `5e` and `s7e`: cells A2:B181, the columns `Integrated_Optical_Density_of_HIF1a` and `Integrated_Optical_Density_of_CRMP4`;
   - sheets `5f` and `s7d`: cells A2:B221, the same two columns.

   `PMC13788032-ihc-optical-density.csv` in this repository is a transcription of those 2,400 cells, one row per cell, so you can check it against the original. `transcribe.py` made it from the workbook.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Communications-Biology-2026-PMC13788032-10.1038--s42003-026-10749-0-ihc-optical-density.git
   cd Communications-Biology-2026-PMC13788032-10.1038--s42003-026-10749-0-ihc-optical-density
   ```
3. **Install.** You need Python 3. Then run:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   sheet 5d  Negative PBR1/4                       100 of  100
   sheet 5d  Positive PBR1/4                       100 of  100
   sheet 5d  Negative PBR2/4                       100 of  100
   sheet 5d  Positive PBR2/4                       100 of  100
   sheet 5d  Negative PBR3/4                       100 of  100
   sheet 5d  Positive PBR3/4                       100 of  100
   sheet 5d  Negative PBR2/3                       100 of  100
   sheet 5d  Positive PBR2/3                       100 of  100
   sheet 5e  Integrated_Optical_Density_of_HIF1a   180 of  180
   sheet 5e  Integrated_Optical_Density_of_CRMP4   180 of  180
   sheet 5f  Integrated_Optical_Density_of_HIF1a   220 of  220
   sheet 5f  Integrated_Optical_Density_of_CRMP4   220 of  220
   sheet s7d Integrated_Optical_Density_of_HIF1a   220 of  220
   sheet s7d Integrated_Optical_Density_of_CRMP4   220 of  220
   sheet s7e Integrated_Optical_Density_of_HIF1a   180 of  180
   sheet s7e Integrated_Optical_Density_of_CRMP4   180 of  180

   2400 of 2400 published cells reproduced
   ```
   If it worked, the last line reads `2400 of 2400 published cells reproduced` and the exit status is 0. The script also writes `compare.csv`, which lists the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste this into a plain Python session:
   ```python
   import numpy as np
   rs = np.random.RandomState(123)
   print(np.round(rs.normal(8000, 2500, 100)[:4], 1))
   rs = np.random.RandomState(42)
   hif = np.maximum(rs.normal(10, 4, 180), 0.5)
   crmp = 7.5 + 0.25 * hif + rs.normal(0, 1.8, 180)
   print(np.round(hif[:3], 2), np.round(crmp[:3], 2))
   ```
   It prints:
   ```
   [ 5285.9 10493.4  8707.4  4234.3]
   [11.99  9.45 12.59] [11.62  8.32  8.72]
   ```
   These are the published cells:

   | printed | published cell |
   |---|---|
   | 5285.9, 10493.4, 8707.4, 4234.3 | sheet `5d`, `Negative PBR1/4`, C2:C5 |
   | 11.99, 9.45, 12.59 | sheet `5e`, `Integrated_Optical_Density_of_HIF1a`, A2:A4 |
   | 11.62, 8.32, 8.72 | sheet `5e`, `Integrated_Optical_Density_of_CRMP4`, B2:B4 |

## Dataset

The workbook is the paper's Source Data file. Its other sheets hold qPCR, ChIP and micro-4C values for Figs. 2–4 and Supplementary Figs. 1, 2, 5 and 6. The five sheets reproduced here are the IHC quantification of 100 colorectal cancer cases, grouped by p53 mutation status. Sheet 5d has 100 rows labelled WT, DB, TET and Other. Sheets 5e, 5f, s7d and s7e have 180, 220, 220 and 180 rows of paired HIF1α and CRMP4 integrated optical densities for the WT, Other, DB and TET groups.

What the paper says about them:

- Fig. 5 caption: "In the consecutive sections, promoter-proximal interaction situation as well as the histochemical positive staining of CRMP4 and HIF1α in each cell are recorded by QuPath. Integrated optical density is calculated by mean optical density x area. d Violin-scatter dot plot shows the positive correlation between CRMP4 expression and promoter-proximal interaction in different CRC groups by Spearman's rank correlation analysis. Scatter plots show the positive correlation between the expression of CRMP4 and HIF1α in WT ( e ) and Other ( f ) groups by Pearson correlation analysis."
- Methods, Immunohistochemistry (IHC): "Five random fields were picked in each section, and the immunoactivities of CRMP4 and HIF1α in each cell were quantified using QuPath Software (0.5.1). Integrated optical density (IOD) is calculated by mean optical density x area."
- Methods, Statistics and reproducibility: "Pearson correlation was used to analyze the correlation between the expression of CRMP4 and HIF1α from IHC data (Fig. 5e, f ). Spearman correlation was used to analyze the correlation between the expression of CRMP4 and p53-mediated DNA intearctions status (Fig. 5d )."
- Results: "the expression of CRMP4 also showed a positive correlation with expression of HIF1α only in CRC with wild type p53 (Fig. 5e ) and mutant p53 in other domains (Fig. 5f ), but no correlation with CRC of mutant p53 in DB and TET domains (Supplementary Fig. 7d, e )."
- Supplementary Information, Supplementary Figure 7 caption: "(d, e) Scatter plots show no correlation between the expression of CRMP4 and HIF1α in DB (d) and TET (e) groups by Pearson correlation analysis."
- Data availability: "Source data underlying all main figures and relevant Supplementary Figs. are provided with this paper as a Supplementary Data file."

The only mention of randomness in the article is the "Five random fields" sentence above, which describes how microscope fields were chosen.

## Finding

```python
import numpy as np

# Sheet 5d: CRMP4 integrated optical density, 100 cases (rows) x 8 columns
groups = ["WT"] * 33 + ["DB"] * 15 + ["TET"] * 22 + ["Other"] * 30   # column B
rs = np.random.RandomState(123)
sheet_5d = {}
for pair in ["PBR1/4", "PBR2/4", "PBR3/4", "PBR2/3"]:
    sheet_5d["Negative " + pair] = np.round(rs.normal(8000, 2500, 100), 1)    # 100 draws
    sheet_5d["Positive " + pair] = np.round(rs.normal(14000, 2500, 100), 1)   # next 100 draws

# Sheet 5e (WT, Fig. 5e): 180 rows
rs = np.random.RandomState(42)
hif = np.maximum(rs.normal(10, 4, 180), 0.5)            # HIF1a, held at 0.5 or above
crmp = 7.5 + 0.25 * hif + rs.normal(0, 1.8, 180)        # CRMP4 from HIF1a plus noise
sheet_5e = np.column_stack([np.round(hif, 2), np.round(crmp, 2)])

# Sheet 5f (Other, Fig. 5f): 220 rows
rs = np.random.RandomState(21)
hif = np.clip(rs.normal(50, 12, 220), 20, 80)           # HIF1a, held within 20-80
crmp = np.minimum(-5 + 0.55 * hif + rs.normal(0, 10, 220), 60)   # CRMP4, capped at 60
sheet_5f = np.column_stack([np.round(hif, 2), np.round(crmp, 2)])

# Sheet s7d (DB, Supplementary Fig. 7d): 220 rows, stored unrounded
rs = np.random.RandomState(42)
hif = np.clip(rs.normal(50, 12, 220), 20, 80)           # HIF1a
crmp = np.clip(rs.normal(50, 10, 220), 20, 80)          # CRMP4, independent of HIF1a
sheet_s7d = np.column_stack([hif, crmp])

# Sheet s7e (TET, Supplementary Fig. 7e): 180 rows
rs = np.random.RandomState(7)
hif = np.maximum(rs.normal(10, 4, 180), 0.5)            # HIF1a (no draw falls below 0.5)
crmp = 10.5 - 0.05 * hif + rs.normal(0, 3, 180)         # CRMP4 from HIF1a plus noise
sheet_s7e = np.column_stack([np.round(hif, 2), np.round(crmp, 2)])

# Write the sheets
np.savetxt("sheet_5d.csv", np.column_stack(list(sheet_5d.values())), fmt="%.1f", delimiter=",",
           header=",".join(sheet_5d), comments="")
np.savetxt("sheet_5e.csv", sheet_5e, fmt="%.2f", delimiter=",")
np.savetxt("sheet_5f.csv", sheet_5f, fmt="%.2f", delimiter=",")
np.savetxt("sheet_s7d.csv", sheet_s7d, fmt="%.17g", delimiter=",")   # full precision; the workbook keeps 15 digits
np.savetxt("sheet_s7e.csv", sheet_s7e, fmt="%.2f", delimiter=",")
```

- **Sheet 5d.** One seed-123 stream fills the eight columns left to right, 100 draws each (draws 0–799). Negative columns are normal with mean 8,000 and Positive columns normal with mean 14,000, SD 2,500 for both, rounded to 0.1. The group labels in column B are sorted blocks of 33, 15, 22 and 30, the N values in the Fig. 5d legend. They are not drawn from the stream.
- **Sheets 5e and s7e.** HIF1α is `normal(10, 4)` rounded to 0.01. In 5e, the one negative draw is printed as 0.5. CRMP4 uses the next 180 draws of the same stream. It is `7.5 + 0.25 × HIF1α + 1.8 z` in 5e and `10.5 − 0.05 × HIF1α + 3 z` in s7e, computed from the unrounded HIF1α values (after the 0.5 floor in 5e).
- **Sheet 5f.** HIF1α is `normal(50, 12)` held within 20–80. CRMP4 is `−5 + 0.55 × HIF1α + 10 z` from draws 220–439, capped at 60. Its lower end is not held: 11 cells are negative.
- **Sheet s7d.** It uses seed 42, like 5e. HIF1α is `normal(50, 12)` and CRMP4 is an independent `normal(50, 10)` (draws 220–439), both held within 20–80. The values are stored unrounded, at 15 significant digits.
- The paper does not say that any of these values were simulated. It describes them as QuPath measurements (see "Dataset").

See "How to reproduce" to run and check it.

## Published vs generated values

First and last cell of every column; all 2,400 cells are in `compare.csv` (built by `make_tables.py`).

<table>
<tr><th>sheet</th><th>column</th><th>cell</th><th>published</th><th>generated (as printed)</th></tr>
<tr><td>5d</td><td>Negative PBR1/4</td><td>C2</td><td>5285.9</td><td>5285.9</td></tr>
<tr><td>5d</td><td>Negative PBR1/4</td><td>C101</td><td>7052.1</td><td>7052.1</td></tr>
<tr><td>5d</td><td>Positive PBR1/4</td><td>D2</td><td>15605.1</td><td>15605.1</td></tr>
<tr><td>5d</td><td>Positive PBR1/4</td><td>D101</td><td>13455.1</td><td>13455.1</td></tr>
<tr><td>5d</td><td>Negative PBR2/4</td><td>E2</td><td>9758.3</td><td>9758.3</td></tr>
<tr><td>5d</td><td>Negative PBR2/4</td><td>E101</td><td>10049.4</td><td>10049.4</td></tr>
<tr><td>5d</td><td>Positive PBR2/4</td><td>F2</td><td>15912.6</td><td>15912.6</td></tr>
<tr><td>5d</td><td>Positive PBR2/4</td><td>F101</td><td>14610.1</td><td>14610.1</td></tr>
<tr><td>5d</td><td>Negative PBR3/4</td><td>G2</td><td>11835.2</td><td>11835.2</td></tr>
<tr><td>5d</td><td>Negative PBR3/4</td><td>G101</td><td>7644.9</td><td>7644.9</td></tr>
<tr><td>5d</td><td>Positive PBR3/4</td><td>H2</td><td>15880.1</td><td>15880.1</td></tr>
<tr><td>5d</td><td>Positive PBR3/4</td><td>H101</td><td>10816.1</td><td>10816.1</td></tr>
<tr><td>5d</td><td>Negative PBR2/3</td><td>I2</td><td>10851.6</td><td>10851.6</td></tr>
<tr><td>5d</td><td>Negative PBR2/3</td><td>I101</td><td>10382.1</td><td>10382.1</td></tr>
<tr><td>5d</td><td>Positive PBR2/3</td><td>J2</td><td>14096.1</td><td>14096.1</td></tr>
<tr><td>5d</td><td>Positive PBR2/3</td><td>J101</td><td>13999.8</td><td>13999.8</td></tr>
<tr><td>5e</td><td>HIF1a IOD</td><td>A2</td><td>11.99</td><td>11.99</td></tr>
<tr><td>5e</td><td>HIF1a IOD</td><td>A181</td><td>20.88</td><td>20.88</td></tr>
<tr><td>5e</td><td>CRMP4 IOD</td><td>B2</td><td>11.62</td><td>11.62</td></tr>
<tr><td>5e</td><td>CRMP4 IOD</td><td>B181</td><td>11.23</td><td>11.23</td></tr>
<tr><td>5f</td><td>HIF1a IOD</td><td>A2</td><td>49.38</td><td>49.38</td></tr>
<tr><td>5f</td><td>HIF1a IOD</td><td>A221</td><td>51.05</td><td>51.05</td></tr>
<tr><td>5f</td><td>CRMP4 IOD</td><td>B2</td><td>21.2</td><td>21.20</td></tr>
<tr><td>5f</td><td>CRMP4 IOD</td><td>B221</td><td>11.83</td><td>11.83</td></tr>
<tr><td>s7d</td><td>HIF1a IOD</td><td>A2</td><td>55.9605698361347</td><td>55.9605698361347</td></tr>
<tr><td>s7d</td><td>HIF1a IOD</td><td>A221</td><td>50.9824896726358</td><td>50.9824896726358</td></tr>
<tr><td>s7d</td><td>CRMP4 IOD</td><td>B2</td><td>73.146585666735</td><td>73.146585666735</td></tr>
<tr><td>s7d</td><td>CRMP4 IOD</td><td>B221</td><td>49.4445230110338</td><td>49.4445230110338</td></tr>
<tr><td>s7e</td><td>HIF1a IOD</td><td>A2</td><td>16.76</td><td>16.76</td></tr>
<tr><td>s7e</td><td>HIF1a IOD</td><td>A181</td><td>12.66</td><td>12.66</td></tr>
<tr><td>s7e</td><td>CRMP4 IOD</td><td>B2</td><td>8.23</td><td>8.23</td></tr>
<tr><td>s7e</td><td>CRMP4 IOD</td><td>B181</td><td>7.51</td><td>7.51</td></tr>
</table>

## Figure 5 and Supplementary Figure 7 compared with the source data

Each row compares a correlation printed on the published panel with the same statistic recomputed from the file. For the scatter panels it also compares the file's value ranges with the panel's labelled axes (`figure_comparison.csv`, written by `checks.py`). The figures are raster images, so dots were not counted.

| panel | sheet | file values | statistic | printed in figure | recomputed from file | file HIF1α range | figure x axis | file CRMP4 range | figure y axis |
|---|---|---|---|---|---|---|---|---|---|
| Fig. 5d PBR1/4 | 5d | 200 | Spearman R | 0.522 | 0.766 | | | 1003.5 to 20495.8 | 0 to 25,000 |
| Fig. 5d PBR2/4 | 5d | 200 | Spearman R | 0.374 | 0.803 | | | 2618.8 to 19141.2 | 0 to 25,000 |
| Fig. 5d PBR3/4 | 5d | 200 | Spearman R | 0.662 | 0.792 | | | 1421.4 to 20399.6 | 0 to 25,000 |
| Fig. 5d PBR2/3 | 5d | 200 | Spearman R | 0.305 | 0.764 | | | 2532.3 to 22928.9 | 0 to 25,000 |
| Fig. 5e (WT) | 5e | 360 | Pearson R | 0.385 | 0.458 | 0.50 to 20.88 | 0 to 10,000 | 4.89 to 16.64 | 0 to 20,000 |
| Fig. 5f (Other) | 5f | 440 | Pearson R | 0.427 | 0.581 | 20.00 to 80.00 | 0 to 12,000 | -8.70 to 60.00 | 0 to 20,000 |
| Supplementary Fig. 7d (DB) | s7d | 440 | Pearson R | none | -0.050 | 20.00 to 80.00 | 0 to 6,000 | 20.00 to 73.15 | 0 to 25,000 |
| Supplementary Fig. 7e (TET) | s7e | 360 | Pearson R | none | -0.239 | 0.85 to 19.04 | 0 to 10,000 | 2.91 to 18.57 | 0 to 25,000 |

- **Fig. 5d.** The file's values span about the same range as the published violins. Between 0 and 7 of the 100 values per column lie outside each violin half as measured from the image (observation 10). The shapes differ. For example, the published Negative PBR2/4 half is widest at about 11,600, while the file's values for that column peak near 8,250 (median 7,773). The published Positive PBR2/4 half is widest at about 9,900, against a file peak near 13,400. The printed Spearman R values (0.305–0.662) are lower than those recomputed from the file (0.764–0.803).
- **Fig. 5e and 5f.** The panels' axes are labelled 0–10,000 and 0–12,000 (HIF1α) and 0–20,000 (CRMP4), with their dots spread across thousands. The file's values are 0.5–80 on both axes. The printed R (0.385, 0.427) differs from the file's r (0.458, 0.581).
- **Supplementary Fig. 7d, e.** The axes again run to thousands, while the file's values are below 81. The panels print no R. The file gives r = −0.050 for DB and r = −0.239 (p = 0.0012) for TET (observation 4). The caption says these panels show "no correlation".

## Figure overlays

The article's licence (CC BY-NC-ND 4.0) does not allow sharing adapted material, so the comparison images drawn on the published figure are kept locally and not in this repository. The committed images replot the file's values only. Red dots are cells that `replay.py` reproduces (all of them). Each panel title gives the statistic the published panel prints next to the one recomputed from the file.

![Fig. 5: published, and with the Source Data values drawn on top](overlays/figure_5_replot.png)

Fig. 5d–f of Chen et al. 2026 (CC BY-NC-ND 4.0), replotted from the Source Data values; no published pixels are reproduced.

![Fig. S7: published, and with the Source Data values drawn on top](overlays/figure_S7_replot.png)

Supplementary Fig. 7d, e of Chen et al. 2026 (CC BY-NC-ND 4.0), replotted from the Source Data values; no published pixels are reproduced.

## Blocks by seed

One generator (NumPy's legacy `RandomState`, normal draws) and four seeds produce all 16 columns.

| seed | generator | columns | cells | draws used (0-based) | where |
|---|---|---|---|---|---|
| 123 | NumPy `RandomState.normal` | 8 | 800 | 0-799 | sheet 5d: Negative PBR1/4 0-99, Positive PBR1/4 100-199, Negative PBR2/4 200-299, Positive PBR2/4 300-399, Negative PBR3/4 400-499, Positive PBR3/4 500-599, Negative PBR2/3 600-699, Positive PBR2/3 700-799 |
| 42 | NumPy `RandomState.normal` | 4 | 800 | 0-439 | sheet 5e: HIF1a IOD 0-179, CRMP4 IOD 180-359; sheet s7d: HIF1a IOD 0-219, CRMP4 IOD 220-439 |
| 21 | NumPy `RandomState.normal` | 2 | 440 | 0-439 | sheet 5f: HIF1a IOD 0-219, CRMP4 IOD 220-439 |
| 7 | NumPy `RandomState.normal` | 2 | 360 | 0-359 | sheet s7e: HIF1a IOD 0-179, CRMP4 IOD 180-359 |
| **total** | | **16** | **2400** | | |

Seed 42 is restarted for sheet s7d, so its first 180 HIF1α values use the same draws as sheet 5e's HIF1α (WT), on another scale. Observation 8 shows this from the published numbers alone. Within each sheet, the draws run on with no gap.

## Supporting observations

`python checks.py` prints these; none uses a random-number generator.

1. Sheet 5d's 100 rows are sorted into WT 33, DB 15, TET 22 and Other 30, which equals the N values in the Fig. 5d legend. Every row has a value in all eight Negative and Positive columns.
2. The 5d column means are 7,762–8,086 (Negative) and 13,666–14,271 (Positive), with SDs of 2,210–2,835.
3. Spearman correlation of interaction status with the 5d values is 0.764–0.803 per PBR pair (p ≤ 6.7e-40). Fig. 5d prints 0.522, 0.374, 0.662 and 0.305.
4. Pearson r of HIF1α with CRMP4 is 0.458 (5e), 0.581 (5f), −0.050 (s7d, p = 0.46) and −0.239 (s7e, p = 0.0012).
5. Every value in the four scatter sheets is below 81, while the corresponding panels' axes run to 6,000–25,000 (table above).
6. Some values sit at round bounds. Sheet 5e has one HIF1α cell at exactly 0.5. Sheet 5f has 6 HIF1α cells at 20 or 80 and one CRMP4 cell at exactly 60. Sheet s7d has 3 HIF1α cells and 1 CRMP4 cell at 20 or 80.
7. Sheet 5f's CRMP4 column has 11 negative integrated optical densities, the lowest −8.7. No other IHC sheet has a negative value.
8. For all 178 rows not held at a bound, sheet 5e's HIF1α and the first 180 rows of s7d's HIF1α satisfy (5e − 10)/4 = (s7d − 50)/12 to within 5e's rounding (r = 1.000000). The two sheets are the WT and DB groups.
9. Sheet s7d is stored with 15 significant digits (12–13 decimals); the other sheets have 1 or 2 decimals.
10. Measured from the published image (calibrated on its 0 and 25,000 ticks), the Fig. 5d violin halves span the file's ranges to within a few values: 0–7 of 100 per column fall outside. Their widest points differ from the file's peaks by up to about 4,300 (Positive PBR3/4: 18,688 against 14,410).

## Not explained

- **How the published figures relate to the file.** The scatter panels' axes are in the thousands and the file's values are below 81, so the panels were drawn from other numbers than the file holds. Every printed correlation also differs from the file's. We did not find those other numbers.
- **Clipping bounds.** We could not determine the upper bound on 5e and s7e HIF1α (no draw reaches one) or the lower bound on 5f CRMP4 (none is applied above −8.7). `np.maximum` and `np.minimum` here are the simplest form that reproduces every cell.
- **Other sheets.** The screen tested 1,961 sequences of the workbook and reported matches only in these five sheets. A separate CPU screen of sheet s1g (`screen/s1g_screen.json`, 4 columns) found nothing. The qPCR, ChIP and micro-4C sheets were not examined further here.

## Open checks

- Count the dots in Fig. 5d–f and Supplementary Fig. 7d, e and compare them with the file's 100, 180, 220, 220 and 180 rows. The figures are raster images, so this was not done.
- In Fig. 5d, the colours of the dots in the Negative halves look mostly DB and TET, and those in the Positive halves mostly WT and Other. In sheet 5d, every case has a value in both columns. A per-colour count was not made.
- Supplementary Table 2 (p53 mutation status of the 100 cases) was not compared with the 5d group sizes.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `RandomState.normal(loc, scale, n)` returns `loc + scale × z`, where `z` is NumPy's legacy polar-method Gaussian. The polar method makes normals in pairs. Every call here asks for an even number (100, 180 or 220), so no cached value carries over between calls. Each sheet is therefore one continuous stream from a fresh seed.
- Sheet s7d stores the doubles cut (not rounded) to 15 significant digits, which is how Excel keeps a pasted number with more digits. `replay.py` compares s7d that way: all 440 cells equal the cut value exactly. Rounding to 15 digits would miss many of them.
- In 5e and 5f, CRMP4 is computed from the HIF1α value after its bound is applied (as in `replay.py`), not from the raw draw.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(123)`, then `np.random.normal(8000, 2500, 100)` | — | 0–99 | 100 of 100 |
| F1B2 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(123)`, then `np.random.normal(14000, 2500, 200)` | — | 100–199 | 100 of 100 |
| F1B3 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(123)`, then `np.random.normal(8000, 2500, 300)` | — | 200–299 | 100 of 100 |
| F1B4 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(123)`, then `np.random.normal(14000, 2500, 400)` | — | 300–399 | 100 of 100 |
| F1B5 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(123)`, then `np.random.normal(8000, 2500, 500)` | — | 400–499 | 100 of 100 |
| F1B6 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(123)`, then `np.random.normal(14000, 2500, 600)` | — | 500–599 | 100 of 100 |
| F1B7 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(123)`, then `np.random.normal(8000, 2500, 700)` | — | 600–699 | 100 of 100 |
| F1B8 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(123)`, then `np.random.normal(14000, 2500, 800)` | — | 700–799 | 100 of 100 |
| F2B1 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(10, 4, 180)` | — | 0–179 | 179 of 179 |
| F3B1 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(21)`, then `np.random.normal(50, 12, 220)` | — | 0–219 | 214 of 214 |
| F4B1 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(50, 10, 440)` | — | 220–439 | 219 of 219 |
| F4B2 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(50, 12, 220)` | — | 0–219 | 217 of 217 |
| F5B1 | 42003_2026_10749_MOESM3_ESM.xlsx  | `np.random.seed(7)`, then `np.random.normal(10, 4, 180)` | — | 0–179 | 180 of 180 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `PMC13788032-ihc-optical-density.csv` | the 2,400 published cells (sheet, cell, group, column, value) |
| `transcribe.py` | writes that CSV from the workbook |
| `replay.py` | regenerates every cell with NumPy and writes `compare.csv` |
| `compare.csv` | published, generated and diff for every cell |
| `checks.py` | generator-free observations; writes `figure_comparison.csv` |
| `figure_comparison.csv` | file statistics and ranges against the published panels |
| `figure_5d_violins.csv` | Fig. 5d violin extents and widest points, measured from the published image |
| `make_overlays.py` | writes the replots in `overlays/` (and, with the PDF, the local overlay and the violin measurements) |
| `make_tables.py` | prints the README's tables from `compare.csv` |
| `overlays/` | `figure_5_replot.png`, `figure_S7_replot.png` |
| `screen/` | the CPU screen of sheet s1g and its input |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This project is supported by Jiangsu Province High-level Innovation and Entrepreneurship Talent Plan (JSSCBS20222022), Jiangsu Province Traditional Chinese Medicine Society Climbing Program Project (ZXFZ2024075, ZXFZ2026108), Gusu Health Talent Training Project (GSWS2024065), Suzhou Medical Health Science and Technology Innovation project (SYW2024157, SYW2024158, SYWD2025313), Suzhou Science and Education Youth Science and Technology Project (MSXM2025077, KJXW2023080), Suzhou Traditional Chinese Medicine Science and Technology Development Program (ZYMS202647), Science and Technology Project of Suzhou Preventive Medicine Association (SZSYFYXH-KJ-ZD-2026-32), Science and Technology Planning Fund of Affiliated Hospital of Xuzhou Medical University (XYFM202424, XYFY202306), Program of Developing Public Health through Science and Education of Wujiang District, Suzhou (wwk202306)."
