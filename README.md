# Reproducing data in "Phenotypic characterization of Landim and Pafúri goat populations in Southern Mozambique based on morpho-structural traits and zoometric indices" with a random number generator

**Paper.** Culhe D. T., Matola M. F., Muatareque E., et al. "Phenotypic characterization of
Landim and Pafúri goat populations in Southern Mozambique based on morpho-structural traits and
zoometric indices." *PLOS One* 2026; 21(6): e0331271, published 17 June 2026.
[doi:10.1371/journal.pone.0331271](https://doi.org/10.1371/journal.pone.0331271) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13274890).

**Dataset.** The S1 File (`pone.0331271.s001.xlsx`) is described as "the raw data used for the
analysis of qualitative morphological traits, morphometric measurements, and calculated zoometric
indices of the goats included in the study". The Data Availability statement says "All relevant
data are within the manuscript and its Supporting Information files".

According to the Methods, the dataset covers 77 Landim and 60 Pafúri goats at the Chobela Research
Station (131 females, 6 males). Measurements were "obtained through a linear body measurement using
a standard zoometric measuring tape", and qualitative traits were "recorded through direct visual
inspection". `s1_file.csv` is the dataset's 18 data columns, transcribed from the workbook.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Finding

The dataset is reproduced exactly, all **1,858 cells**, by NumPy's legacy generator with seed 42:

```python
import numpy as np

# Block names rXcY refer to the S1 sheet "Morphometric_Data":
#   r1 = Landim, 77 goats, spreadsheet rows 2-78 (L001-L077)
#   r2 = Pafúri, 60 goats, spreadsheet rows 79-138 (P001-P060)
#   c1-c7  = Head_Length, Head_Width, Ear_Length, Horn_Length, Withers_Height, Thoracic_Perimeter, Body_Length
#   c8-c15 = Coat_Colour, Facial_Profile, Ear_Type, Beard_Presence, Horn_Shape, Horn_Orientation, Hair_Type, Apparent_Weight

def choice(options, n, p):                               # np.random.choice with p rescaled to sum to 1
    return np.random.choice(options, n, p=np.array(p) / sum(p))   # (Table 3 rows can sum to 99.9 or 100.1)

np.random.seed(42)                                       # one seed for the whole stream

# Measurements: normal(mean, SD) with the mean ± SD printed in Table 4, rounded to 2 decimals
r1c1 = np.round(np.random.normal(17.3, 0.65, 77), 2)     # Landim  "Head_Length_cm"
r1c2 = np.round(np.random.normal(11.1, 0.57, 77), 2)     # Landim  "Head_Width_cm"
r1c3 = np.round(np.random.normal(13.1, 0.52, 77), 2)     # Landim  "Ear_Length_cm"
r1c4 = np.round(np.random.normal(19.2, 0.83, 77), 2)     # Landim  "Horn_Length_cm"
r1c5 = np.round(np.random.normal(58.7, 1.20, 77), 2)     # Landim  "Withers_Height_cm"
r1c6 = np.round(np.random.normal(66.9, 1.25, 77), 2)     # Landim  "Thoracic_Perimeter_cm"
r1c7 = np.round(np.random.normal(67.3, 1.73, 77), 2)     # Landim  "Body_Length_cm"
r2c1 = np.round(np.random.normal(17.4, 0.75, 60), 2)     # Pafúri  "Head_Length_cm"
r2c2 = np.round(np.random.normal(11.2, 0.59, 60), 2)     # Pafúri  "Head_Width_cm"
r2c3 = np.round(np.random.normal(13.2, 0.49, 60), 2)     # Pafúri  "Ear_Length_cm"
r2c4 = np.round(np.random.normal(19.0, 0.80, 60), 2)     # Pafúri  "Horn_Length_cm"
r2c5 = np.round(np.random.normal(58.5, 1.66, 60), 2)     # Pafúri  "Withers_Height_cm"
r2c6 = np.round(np.random.normal(67.2, 2.27, 60), 2)     # Pafúri  "Thoracic_Perimeter_cm"
r2c7 = np.round(np.random.normal(67.1, 6.11, 60), 2)     # Pafúri  "Body_Length_cm"

# Qualitative traits, continuing the same stream: p = Table 3 percentages (coat colour: inferred).
# c10 (Ear_Type) and r2c9 (Pafúri Facial_Profile) are constant and take no draws.
COAT = ["Spotted/Mixed", "Brown", "Black", "White"]
r1c8  = choice(COAT, 77, [0.32, 0.29, 0.24, 0.15])                                           # Landim  "Coat_Colour"
r2c8  = choice(COAT, 60, [0.30, 0.30, 0.20, 0.20])                                           # Pafúri  "Coat_Colour"
r1c9  = choice(["Convex", "Concave"], 77, [0.579, 0.421])                                    # Landim  "Facial_Profile"
r2c11 = choice(["Yes", "No"], 60, [0.367, 0.633])                                            # Pafúri  "Beard_Presence"
r1c11 = choice(["Yes", "No"], 77, [0.24, 0.76])                                              # Landim  "Beard_Presence"
r1c12 = choice(["Straight", "Spiral", "Curved"], 77, [0.368, 0.316, 0.316])                  # Landim  "Horn_Shape"
r1c13 = choice(["Curved backward", "Curved upward", "Lateral"], 77, [0.368, 0.368, 0.263])   # Landim  "Horn_Orientation"
r2c12 = choice(["Spiral", "Curved"], 60, [0.824, 0.176])                                     # Pafúri  "Horn_Shape"
r2c13 = choice(["Lateral", "Curved backward"], 60, [0.824, 0.176])                           # Pafúri  "Horn_Orientation"
r1c14 = choice(["Short", "Medium", "Long"], 77, [0.70, 0.25, 0.05])                          # Landim  "Hair_Type"
r2c14 = choice(["Short", "Medium", "Long"], 60, [0.60, 0.30, 0.10])                          # Pafúri  "Hair_Type"
r1c15 = choice(["Heavy", "Intermediate", "Light"], 77, [0.22, 0.50, 0.28])                   # Landim  "Apparent_Weight"
r2c15 = choice(["Heavy", "Intermediate", "Light"], 60, [0.38, 0.47, 0.15])                   # Pafúri  "Apparent_Weight"

for name, block in list(globals().items()):              # print every generated block
    if name[0] == "r" and name[1:2].isdigit():
        print(name, block.tolist())
```

- **Measurements: 959 of 959 cells.** All seven morphometric columns of both breeds are
  reproduced to 2 decimals: head length, head width, ear length, horn length, withers height,
  thoracic perimeter and body length.
  - Each column is `normal(mean, sd, n)`. The `(mean, sd)` pairs are the female "mean ± SD"
    values printed in the paper's **Table 4**. For example, Landim head length is 17.3 ± 0.65 and
    Pafúri body length is 67.1 ± 6.11.
  - The 14 blocks (`r1c1`–`r1c7`, then `r2c1`–`r2c7`) are consecutive pieces of one stream:
    Landim takes draws 0–538 and Pafúri draws 539–958, in spreadsheet column order.
- **Qualitative traits: 899 of 899 cells.** These are coat colour, facial profile, beard, horn
  shape, horn orientation, hair type and apparent weight.
  - Every column that varies within a breed is a `np.random.choice(..., p=...)` block drawn from
    the same stream immediately after the measurements, contiguous from draw 0 to 898.
  - For 11 of the 13 blocks, **p equals the percentages printed in the paper's Table 3**. Examples:
    Landim horn orientation 36.8 / 36.8 / 26.3%, Pafúri beard present 36.7%, Landim hair type
    70 / 25 / 5%, Pafúri apparent weight 38 / 47 / 15%.
  - Each of these 16 published cut-points falls inside the narrow interval the data allow; the
    widest interval is 0.07 and most are under 0.02.
  - For coat colour, p is inferred (see *Not explained*).
- **Columns that take no draws.** Ear type and Pafúri facial profile are constant within each
  breed. In Sex, the males are the last three animals of each breed (L075–L077, P058–P060).

Run `python replay.py` (NumPy only), or `Rscript replay.R` (base R). Either one regenerates every
cell and exits non-zero on any mismatch; `replay.py` also writes `compare.csv`:

    numeric: 959 of 959 cells reproduced
    categorical: 899 of 899 cells reproduced

### Published vs generated, first and last animals of each breed

| Animal | Head length | Head width | Ear length | Horn length | Withers height | Thoracic perimeter | Body length |
|---|---|---|---|---|---|---|---|
| L001 published | 17.62 | 10.93 | 13.25 | 19.38 | 59.36 | 67.09 | 66.09 |
| L001 generated | 17.62 | 10.93 | 13.25 | 19.38 | 59.36 | 67.09 | 66.09 |
| L077 published | 17.36 | 11.23 | 12.72 | 18.71 | 57.79 | 66.94 | 69.04 |
| L077 generated | 17.36 | 11.23 | 12.72 | 18.71 | 57.79 | 66.94 | 69.04 |
| P001 published | 16.97 | 11.42 | 13.13 | 18.95 | 59.53 | 66.71 | 62.11 |
| P001 generated | 16.97 | 11.42 | 13.13 | 18.95 | 59.53 | 66.71 | 62.11 |
| P060 published | 17.07 | 11.32 | 13.02 | 18.94 | 60.13 | 69.94 | 70.58 |
| P060 generated | 17.07 | 11.32 | 13.02 | 18.94 | 60.13 | 69.94 | 70.58 |

`compare.csv` has all 1,858 pairs.

## Supporting observations (`python checks.py`)

1. **Table 4 reports the generator's parameters, not the dataset's statistics.**
   - Table 4 prints the same mean ± SD as the parameters of the normal draws. The dataset's own
     female means and SDs differ from them.
   - Example: Landim withers height is 58.7 ± 1.20 in Table 4, against 58.85 ± 0.99 in the data.
   - A summary computed from the data would match the data. These numbers match the recipe
     instead, which points to the table coming first and the dataset being generated from it.
2. **The published p-values do not follow from the dataset.**
   - Table 4 reports p = 0.856–0.972 for every trait.
   - A one-way ANOVA on the dataset's females gives p = 0.001 for thoracic perimeter,
     0.062 for head width, and 0.16–0.78 for the rest (full table in *Table 4 vs the dataset vs
     the generator* below).
3. **Table 2's coat-colour counts disagree with the dataset.**
   - Landim, Table 2: black 18, brown 21, white 12, spotted 19.
   - Landim, dataset: black 21, brown 21, white 6, spotted 29.
   - Pafúri differs too (white: 10 in the table, 14 in the data).
4. **The zoometric indices use head measurements in place of body measurements.**
   - Table 1 and the workbook compute the "Pelvic Index" as (HW / HL) × 100, which is the same
     formula as the Cephalic Index, so the two columns are identical.
   - Two more indices use head width or head length where an established index measures the
     body:
     - the dactyl-thoracic index uses head width in place of cannon circumference;
     - the transverse and longitudinal pelvic indices use head width and head length in place of
       rump width and rump length.
   - No cannon or rump measurement appears in the Methods or the dataset.
5. **The paper says the analysis was done in R, but R's own generators do not produce the data.**
   The Methods say RStudio 2023.06.1 with `aov()` and `car::leveneTest()`. See the next section.

## Table 4 vs the dataset vs the generator

Table 4 (females only) next to the same statistics recomputed two ways (`python table4_compare.py`):

- **S1 File**: the 74 Landim and 57 Pafúri females in `s1_file.csv`.
- **RNG**: `np.random.seed(42)` then `np.random.normal(mean, sd, n)` with Table 4's own mean and SD,
  in the stream order of `replay.py`. The females are the first 74 and 57 draws of each breed (the
  last three animals of each breed are the males). The unrounded draws are used.

Values are mean ± SD (cm); p is a one-way ANOVA between breeds.

| Trait | Table 4 Landim | Table 4 Pafúri | p (paper) | S1 File Landim | S1 File Pafúri | p (S1 File) | RNG Landim | RNG Pafúri | p (RNG) |
|---|---|---|---|---|---|---|---|---|---|
| Head_Length_cm | 17.3 ± 0.65 | 17.4 ± 0.75 | 0.856 | 17.25 ± 0.60 | 17.41 ± 0.73 | 0.164 | 17.25 ± 0.60 | 17.41 ± 0.73 | 0.166 |
| Head_Width_cm | 11.1 ± 0.57 | 11.2 ± 0.59 | 0.894 | 11.07 ± 0.53 | 11.26 ± 0.68 | 0.062 | 11.07 ± 0.53 | 11.26 ± 0.68 | 0.063 |
| Ear_Length_cm | 13.1 ± 0.52 | 13.2 ± 0.49 | 0.900 | 13.18 ± 0.53 | 13.16 ± 0.50 | 0.781 | 13.18 ± 0.53 | 13.16 ± 0.50 | 0.785 |
| Horn_Length_cm | 19.2 ± 0.83 | 19.0 ± 0.80 | 0.856 | 19.20 ± 0.85 | 19.00 ± 0.83 | 0.191 | 19.20 ± 0.85 | 19.00 ± 0.83 | 0.190 |
| Withers_Height_cm | 58.7 ± 1.20 | 58.5 ± 1.66 | 0.946 | 58.85 ± 0.99 | 58.63 ± 1.43 | 0.315 | 58.85 ± 0.98 | 58.63 ± 1.43 | 0.316 |
| Thoracic_Perimeter_cm | 66.9 ± 1.25 | 67.2 ± 2.27 | 0.924 | 66.89 ± 1.31 | 67.93 ± 2.15 | 0.001 | 66.89 ± 1.31 | 67.93 ± 2.16 | 0.001 |
| Body_Length_cm | 67.3 ± 1.73 | 67.1 ± 6.11 | 0.972 | 67.02 ± 1.74 | 67.43 ± 5.85 | 0.570 | 67.02 ± 1.74 | 67.43 ± 5.85 | 0.570 |

- The two recomputed columns agree with each other to rounding (the dataset is the generator's
  output rounded to 2 decimals, so p differs only in the third decimal).
- Neither agrees with Table 4. The printed mean ± SD is the recipe's parameter, the recomputed
  value is what the recipe produces from a finite sample.
- Table 4's p-values (0.856–0.972) are all larger than the recomputed ones. Thoracic perimeter is
  significantly different between breeds (p = 0.001) in both the dataset and the generator, against
  p = 0.924 printed. Head width is borderline (0.062).
- Head length and horn length share the printed p = 0.856, but their recomputed p-values are 0.164
  and 0.191.

The p-values also fail a check that needs neither the dataset nor the generator. A t-test (or
one-way ANOVA) on Table 4's own female means, SDs and group sizes (74 and 57) cannot give four of
the seven printed p-values, even allowing each printed mean to be off by up to 0.05 from rounding:

| Trait | p (paper) | p from Table 4's own mean, SD, n | attainable range given rounding |
|---|---|---|---|
| Head_Length_cm | 0.856 | 0.416 | 0.105–1.000 |
| Head_Width_cm | 0.894 | 0.329 | 0.052–1.000 |
| Ear_Length_cm | 0.900 | 0.265 | 0.027–1.000 |
| Horn_Length_cm | 0.856 | 0.167 | 0.039–0.489 (paper outside range) |
| Withers_Height_cm | 0.946 | 0.425 | 0.232–0.690 (paper outside range) |
| Thoracic_Perimeter_cm | 0.924 | 0.337 | 0.201–0.522 (paper outside range) |
| Body_Length_cm | 0.972 | 0.789 | 0.688–0.894 (paper outside range) |

Caveat: the significant thoracic perimeter difference holds under the Methods' female-only
analysis. A two-way breed × sex ANOVA with Type III sums of squares, which keeps the 6 males,
gives p = 0.19.

## Table 5 vs the dataset

Zoometric indices computed from the S1 measurements with the Table 1 formulas (the workbook's own
index columns give the same values), against Table 5 (`python table3_table5_compare.py`).
p-values are one-way ANOVAs between breeds on females only; **bold** marks a significant
difference where the paper reports none.

**Females** (Landim n = 74, Pafúri n = 57):

| Index (formula) | Landim: paper | Landim: SI | Pafúri: paper | Pafúri: SI | p: paper | p: SI |
|---|---|---|---|---|---|---|
| Body (BL/TP) | 99.5 ± 3.16 | 100.2 ± 3.45 | 99.7 ± 9.73 | 99.4 ± 9.21 | 0.829 | 0.451 |
| Cephalic (HW/HL) | 64.1 ± 4.09 | 64.2 ± 3.63 | 64.1 ± 4.37 | 64.8 ± 4.36 | 1.000 | 0.423 |
| Thoracic (TP/WH)¹ | 114.1 ± 4.72 | 113.7 ± 3.24 | 114.8 ± 5.39 | 115.9 ± 5.17 | 0.532 | **0.003** |
| Proportionality (WH/BL) | 87.7 ± 2.86 | 87.9 ± 2.80 | 87.2 ± 8.33 | 87.6 ± 8.19 | 0.691 | 0.816 |
| Lateral body (BL/HW) | 6.1 ± 0.37 | 6.07 ± 0.33 | 6.0 ± 0.34 | 6.00 ± 0.57 | 0.174 | 0.385 |
| Anamorphosis (TP²/WH) | 76.4 ± 4.28 | 76.1 ± 3.49 | 78.3 ± 5.56 | 78.9 ± 5.83 | 0.108 | **0.001** |
| Pelvic (HW/HL)² | 64.1 ± 3.89 | 64.2 ± 3.63 | 64.1 ± 4.18 | 64.8 ± 4.36 | 0.948 | 0.423 |
| Dactyl-thoracic (HW/TP) | 16.5 ± 1.11 | 16.5 ± 0.80 | 16.4 ± 1.09 | 16.6 ± 1.15 | 0.606 | 0.755 |
| Dactyl-costal (HW/BL) | 16.4 ± 1.10 | 16.5 ± 0.92 | 16.2 ± 1.04 | 16.8 ± 1.58 | 0.392 | 0.193 |
| Transverse pelvic (HW/WH) | 18.9 ± 1.39 | 18.8 ± 1.00 | 18.9 ± 1.34 | 19.2 ± 1.30 | 0.778 | **0.042** |
| Longitudinal pelvic (HL/WH) | 29.4 ± 2.02 | 29.3 ± 1.12 | 29.7 ± 2.08 | 29.7 ± 1.41 | 0.396 | 0.079 |

¹ Table 1 defines the thoracic index as WH/TP × 100, and the workbook computes it that way
(≈ 88). Table 5's values (≈ 114) correspond to the inverse, TP/WH × 100, which is shown here.
With WH/TP the dataset's p-value is 0.004.
² Table 1 gives the pelvic index the same formula as the cephalic index, so the two are identical
in the dataset. Table 5 prints different values and p-values for them (0.948 vs 1.000).

**Males** (n = 3 per breed in the dataset):

| Index | Landim: paper | Landim: SI | Pafúri: paper | Pafúri: SI |
|---|---|---|---|---|
| Body | 99.9 ± 2.28 | 99.9 ± 3.59 | 99.8 ± 9.80 | 102.7 ± 1.50 |
| Cephalic | 64.6 ± 3.59 | 65.7 ± 6.25 | 63.9 ± 5.28 | 66.2 ± 0.98 |
| Thoracic | 114.1 ± 5.62 | 117.2 ± 1.93 | 115.0 ± 5.29 | 114.8 ± 4.87 |
| Proportionality | 89.7 ± 1.86 | 85.4 ± 1.73 | 88.2 ± 8.34 | 84.9 ± 3.48 |
| Lateral body | 6.1 ± 0.45 | 6.06 ± 0.21 | 6.1 ± 0.41 | 6.22 ± 0.04 |
| Anamorphosis | 77.4 ± 3.88 | 78.9 ± 3.52 | 78.5 ± 5.60 | 78.2 ± 4.47 |
| Pelvic | 63.1 ± 4.21 | 65.7 ± 6.25 | 64.1 ± 4.20 | 66.2 ± 0.98 |
| Dactyl-thoracic | 17.5 ± 1.17 | 16.5 ± 0.95 | 16.5 ± 1.12 | 16.5 ± 0.30 |
| Dactyl-costal | 16.5 ± 1.20 | 16.5 ± 0.59 | 16.3 ± 1.14 | 16.1 ± 0.10 |
| Transverse pelvic | 19.0 ± 1.42 | 19.3 ± 0.85 | 19.0 ± 1.54 | 19.0 ± 0.67 |
| Longitudinal pelvic | 30.4 ± 2.30 | 29.5 ± 1.53 | 29.8 ± 2.18 | 28.6 ± 0.62 |

- The female means are within about 1 unit of the dataset; the male means differ by up to about 4.
- Three indices differ significantly between breeds in the dataset (thoracic p = 0.003,
  anamorphosis p = 0.001, transverse pelvic p = 0.042). The paper reports 0.532, 0.108 and 0.778
  and states that no index differed significantly.
- Even from Table 5's own female means, SDs and n, the anamorphosis index gives p = 0.022–0.038
  (allowing for rounding), not 0.108, and the thoracic index gives 0.37–0.50, not 0.532. The other
  nine printed p-values are attainable from the table's own numbers.
- Several printed male SDs are close to the female SDs (Pafúri body index 9.80 vs 9.73,
  proportionality 8.34 vs 8.33), while the dataset's three males give 1.50 and 3.48.

## Table 3 vs the dataset

Percentage of animals per breed in the S1 File against Table 3 (`python table3_table5_compare.py`):

| Trait | Landim: paper | Landim: SI | Pafúri: paper | Pafúri: SI |
|---|---|---|---|---|
| Facial profile, convex | 57.9 | 54.5 | 100 | 100.0 |
| Beard present | 24 | 24.7 | 36.7 | 26.7 |
| Horn shape: straight / spiral / curved | 36.8 / 31.6 / 31.6 | 37.7 / 31.2 / 31.2 | 0 / 82.4 / 17.6 | 0.0 / 85.0 / 15.0 |
| Horn orientation: backward / upward / lateral | 36.8 / 36.8 / 26.3 | 40.3 / 35.1 / 24.7 | 17.6 / 0 / 82.4 | 20.0 / 0.0 / 80.0 |
| Hair: short / medium / long | 70 / 25 / 5 | 68.8 / 27.3 / 3.9 | 60 / 30 / 10 | 65.0 / 26.7 / 8.3 |
| Apparent weight: heavy / intermediate / light | 22 / 50 / 28 | 26.0 / 46.8 / 27.3 | 38 / 47 / 15 | 26.7 / 51.7 / 21.7 |
| Coat pattern: uniform / spotted³ | 75 / 25 | 62.3 / 37.7 | 75 / 25 | 71.7 / 28.3 |
| Ears: erect / pendulous | 100 / 0 | 100.0 / 0.0 | 0 / 100 | 0.0 / 100.0 |

³ The dataset records coat colour, not pattern; "spotted" is `Spotted/Mixed` and "uniform" is
every other colour.

- Only the constant rows (100 % / 0 %) match exactly. The rest scatter around Table 3, as expected
  if Table 3's percentages were the probabilities passed to `np.random.choice` (see *Finding*).
- Several printed percentages cannot be counts out of 77 or 60 animals: Landim horn and facial
  profile values (36.8 / 31.6 / 26.3, 57.9 / 42.1) are counts out of 19, Pafúri horn values (82.4 / 17.6) out of
  17, and Landim head size and shape (28.0 / 42.7 / 29.3, 34.7 / 41.3 / 24.0) out of 75.

## Can R reproduce it?

**Not through ordinary R code.** `r_native_search.R` tries `set.seed(seed); rnorm(...)` under
every one of R's uniform generators (7) and normal methods (5), for seed 42 and seeds 0–100. It
searches every offset in the first 3,000 draws for the first column generated (Landim head
length, `normal(17.3, 0.65)`, 77 values). The best match is **6 of 77** values, which is chance
level. R 4.3.3 was tested.

**Only by rebuilding NumPy's stream by hand.** `replay.R` regenerates all 1,858 cells in base R
(run `Rscript replay.R`). It has to imitate NumPy at every step:
1. **Seeding.** NumPy's `np.random.seed(42)` seeds the same Mersenne Twister that R uses, but
   through `init_genrand(42)`. R's `set.seed(42)` scrambles the seed first. The script computes
   NumPy's state and writes it into `.Random.seed`.
2. **Uniforms.** R's `runif()` returns one 32-bit Mersenne Twister output per draw. NumPy
   combines two outputs into one 53-bit double, and the script does the same.
3. **Normals.** NumPy's legacy `normal()` is the polar Box–Muller method, which caches its second
   value. R's `"Box-Muller"` normal kind is a different algorithm, so the script implements
   NumPy's.
4. **Categories.** `np.random.choice(..., p=)` becomes `findInterval()` on the cumulative
   probabilities.

So the stream is NumPy's legacy `RandomState`: Python with `np.random.seed(42)`, a tool built on
it, or a deliberate reimplementation such as `replay.R`. The data could have been generated in
Python and analysed in R. The language mismatch is not evidence on its own; the evidence is the
reproduction.

## Not explained

- **Coat colour.** Neither breed's coat-colour column is reproduced by the Table 2 percentages
  as printed. `replay.py` uses the roundest probabilities the data allow: Landim
  0.32 / 0.29 / 0.24 / 0.15, Pafúri 0.30 / 0.30 / 0.20 / 0.20. Those match some of Table 2's
  percentages (Landim black 24.0; Pafúri brown 30.0 and black 20.0), but not all of them.
- **The order of the categorical blocks.** The blocks take draws in this order: Landim coat,
  Pafúri coat, Landim facial profile, Pafúri beard, Landim beard, then Landim horn shape and
  orientation, Pafúri horn shape and orientation, hair type and apparent weight. That is not a
  simple loop over columns, and the script lists it explicitly.
- **Table 3 traits that are not in the dataset.** Head size and shape, horn size, ear size and
  position, dorsal line and limb type appear only as percentages in Table 3. The S1 File has no
  per-animal data for them.
- **Table 5.** Its values match neither the generator's inputs nor the dataset (see *Table 5
  vs the dataset*). Where they came from is not known.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-09).
- The authors and the journal have not been contacted.
- A reproduced dataset shows that the published values equal a generator's output. It does not
  show who produced them or why. The Data Availability statement and the S1 caption present the
  file as the study's raw data, and the Methods describe tape measurements and visual inspection
  of 137 animals.

`sources/` (not committed) holds the S1 workbook and the article's Europe PMC XML for local
reference.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts
and this write-up were prepared with AI assistance (Claude); `replay.py` fails unless every
published cell is reproduced.

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Head_Length_cm' | `np.random.seed(42)`, then `np.random.normal(17.3, 0.65, 77)` | — | 0–76 | 77 of 77 |
| F1B2 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Head_Width_cm' | `np.random.seed(42)`, then `np.random.normal(11.1, 0.57, 154)` | — | 77–153 | 77 of 77 |
| F1B3 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Ear_Length_cm' | `np.random.seed(42)`, then `np.random.normal(13.1, 0.52, 231)` | — | 154–230 | 77 of 77 |
| F1B4 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Horn_Length_cm' | `np.random.seed(42)`, then `np.random.normal(19.2, 0.83, 308)` | — | 231–307 | 77 of 77 |
| F1B5 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Withers_Height_cm' | `np.random.seed(42)`, then `np.random.normal(58.7, 1.2, 385)` | — | 308–384 | 77 of 77 |
| F1B6 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Thoracic_Perimeter_cm' | `np.random.seed(42)`, then `np.random.normal(66.9, 1.25, 462)` | — | 385–461 | 77 of 77 |
| F1B7 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Body_Length_cm' | `np.random.seed(42)`, then `np.random.normal(67.3, 1.73, 539)` | — | 462–538 | 77 of 77 |
| F1B8 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Horn_Length_cm' | `np.random.seed(42)`, then `np.random.normal(19, 0.8, 779)` | — | 718–778 | 61 of 61 |
| F1B9 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Head_Length_cm' | `np.random.seed(42)`, then `np.random.normal(17.4, 0.75, 599)` | — | 539–598 | 60 of 60 |
| F1B10 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Head_Width_cm' | `np.random.seed(42)`, then `np.random.normal(11.2, 0.59, 659)` | — | 599–658 | 60 of 60 |
| F1B11 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Ear_Length_cm' | `np.random.seed(42)`, then `np.random.normal(13.2, 0.49, 719)` | — | 659–718 | 60 of 60 |
| F1B12 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Withers_Height_cm' | `np.random.seed(42)`, then `np.random.normal(58.5, 1.66, 839)` | — | 779–838 | 60 of 60 |
| F1B13 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Thoracic_Perimeter_cm' | `np.random.seed(42)`, then `np.random.normal(67.2, 2.27, 899)` | — | 839–898 | 60 of 60 |
| F1B14 | pone.0331271.s001.xlsx [Morphometric_Data], column 'Body_Length_cm' | `np.random.seed(42)`, then `np.random.normal(67.1, 6.11, 959)` | — | 899–958 | 60 of 60 |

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
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `*.csv` (other than `compare.csv`) | the published values, transcribed from the publisher's files |
| `replay.py` | regenerates the values with NumPy and compares every cell; exits non-zero on any mismatch |
| `replay.m` / `replay.R` | the same recipe in MATLAB/Octave or R |
| `checks.py` | internal-consistency checks that need no generator |
| `table3_table5_compare.py` | Tables 3 and 5 vs the same statistics recomputed from the dataset; prints the tables in this README |
| `table4_compare.py` | Table 4 vs the same statistics recomputed from the dataset and from the generator; prints the table in this README |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `sources/` | downloaded papers and data for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

    pip install -r requirements.txt
    python replay.py
    python checks.py
    python table4_compare.py
    python table3_table5_compare.py
    cd rngdetect_replay_kit && python replay.py

**Funding stated** (Funding Statement). "The author(s) received no specific funding for this work."
