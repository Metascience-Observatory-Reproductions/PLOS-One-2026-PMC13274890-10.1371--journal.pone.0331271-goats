"""Regenerate the S1 File dataset of PMC13274890 from np.random.seed(42) and compare it cell by cell.

Paper: "Phenotypic characterization of Landim and Pafúri goat populations in Southern Mozambique
based on morpho-structural traits and zoometric indices", PLOS One 2026, e0331271.
https://doi.org/10.1371/journal.pone.0331271

The S1 File (pone.0331271.s001.xlsx, transcribed in s1_file.csv) has 137 goats: 77 Landim
(L001-L077) and 60 Pafúri (P001-P060). One seeded stream produces, in this order:
  1. the 7 measurement columns of each breed, np.random.normal(mean, sd, n) rounded to 2 decimals,
     with (mean, sd) exactly the "mean ± SD" printed in the paper's Table 4      -> 959 cells;
  2. 13 qualitative columns-by-breed, np.random.choice(options, n, p), with p the percentages
     printed in the paper's Table 3 (coat colour: see README, "Not explained")   -> 899 cells.
Ear type, Pafúri facial profile and Sex take no draws (constant within a breed; the last three
animals of each breed are the males).

Run:  python replay.py      (numpy only; writes compare.csv; exits non-zero on any mismatch)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# ============================ the generating recipe ============================
N = {"Landim": 77, "Pafúri": 60}

TRAITS = ["Head_Length_cm", "Head_Width_cm", "Ear_Length_cm", "Horn_Length_cm",
          "Withers_Height_cm", "Thoracic_Perimeter_cm", "Body_Length_cm"]
TABLE4 = {  # (mean, SD) per trait, as printed in Table 4 (female columns)
    "Landim": [(17.3, 0.65), (11.1, 0.57), (13.1, 0.52), (19.2, 0.83), (58.7, 1.20), (66.9, 1.25), (67.3, 1.73)],
    "Pafúri": [(17.4, 0.75), (11.2, 0.59), (13.2, 0.49), (19.0, 0.80), (58.5, 1.66), (67.2, 2.27), (67.1, 6.11)],
}

COAT = ["Spotted/Mixed", "Brown", "Black", "White"]
TABLE3 = [  # (breed, column, options, p) in the order the blocks draw from the stream
    ("Landim", "Coat_Colour", COAT, [0.32, 0.29, 0.24, 0.15]),          # p inferred, not Table 3
    ("Pafúri", "Coat_Colour", COAT, [0.30, 0.30, 0.20, 0.20]),          # p inferred, not Table 3
    ("Landim", "Facial_Profile", ["Convex", "Concave"], [0.579, 0.421]),
    ("Pafúri", "Beard_Presence", ["Yes", "No"], [0.367, 0.633]),
    ("Landim", "Beard_Presence", ["Yes", "No"], [0.24, 0.76]),
    ("Landim", "Horn_Shape", ["Straight", "Spiral", "Curved"], [0.368, 0.316, 0.316]),
    ("Landim", "Horn_Orientation", ["Curved backward", "Curved upward", "Lateral"], [0.368, 0.368, 0.263]),
    ("Pafúri", "Horn_Shape", ["Spiral", "Curved"], [0.824, 0.176]),
    ("Pafúri", "Horn_Orientation", ["Lateral", "Curved backward"], [0.824, 0.176]),
    ("Landim", "Hair_Type", ["Short", "Medium", "Long"], [0.70, 0.25, 0.05]),
    ("Pafúri", "Hair_Type", ["Short", "Medium", "Long"], [0.60, 0.30, 0.10]),
    ("Landim", "Apparent_Weight", ["Heavy", "Intermediate", "Light"], [0.22, 0.50, 0.28]),
    ("Pafúri", "Apparent_Weight", ["Heavy", "Intermediate", "Light"], [0.38, 0.47, 0.15]),
]

np.random.seed(42)                       # seeded once; every draw below continues the same stream
raw = {b: {} for b in N}                 # exact generator output
gen = {b: {} for b in N}                 # as it would be written to the spreadsheet

# 1. Measurements: Landim takes normal draws 0-538, then Pafúri 539-958
for breed in N:
    for trait, (mean, sd) in zip(TRAITS, TABLE4[breed]):
        raw[breed][trait] = np.random.normal(mean, sd, N[breed])
        gen[breed][trait] = [f"{v:.2f}" for v in raw[breed][trait]]

# 2. Qualitative traits: continue the same stream
for breed, column, options, p in TABLE3:
    p = np.array(p) / np.sum(p)          # Table 3 rows can sum to 99.9 or 100.1
    gen[breed][column] = list(np.random.choice(options, N[breed], p=p))

# ====================== compare with the published dataset ======================
published = list(csv.DictReader(open(HERE / "s1_file.csv", encoding="utf-8")))

out = []                                 # one row per published cell, written to compare.csv
matches = {}                             # (breed, column) -> [cells reproduced, cells]
for breed in N:
    rows = [r for r in published if r["Breed"] == breed]
    for i, r in enumerate(rows):
        for column, values in gen[breed].items():
            m = matches.setdefault((breed, column), [0, 0])
            value = values[i]
            ok = r[column] == value
            m[0] += ok
            m[1] += 1
            if column in TRAITS:         # numeric: exact draw and published - draw
                g = float(raw[breed][column][i])
                d = float(r[column]) - g
                generated, diff = repr(g), ("0" if d == 0 else f"{d:.2e}")
            else:                        # categorical: compared as text
                generated, diff = value, ""
            out.append({"animal": r["Animal_ID"], "column": column, "published": r[column],
                        "generated": generated, "diff": diff})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for breed in N:
    print(f"{breed}: " + ", ".join(f"{c} {k}/{n}" for (b, c), (k, n) in matches.items() if b == breed))

totals = {"numeric": [0, 0], "categorical": [0, 0]}
for (_, column), (k, n) in matches.items():
    t = totals["numeric" if column in TRAITS else "categorical"]
    t[0] += k
    t[1] += n
for kind, (k, n) in totals.items():
    print(f"{kind}: {k} of {n} cells reproduced")

ok = sum(k for k, _ in totals.values())
n = sum(n for _, n in totals.values())
print(f"\n{ok} of {n} published cells reproduced exactly ({totals['numeric'][0]} measurements at "
      f"2 decimals, {totals['categorical'][0]} categorical traits).")
sys.exit(0 if ok == n else 1)
