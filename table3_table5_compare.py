"""Tables 3 and 5 as printed vs the same statistics recomputed from the S1 File (s1_file.csv).

Table 5 (zoometric indices): indices computed from the S1 measurements with the Table 1 formulas,
except the thoracic index, shown as TP/WH x 100 because Table 5's values (~114) correspond to that
inverse of the Table 1 formula WH/TP x 100 (~88). p-values: one-way ANOVA between breeds, females
only (the Methods' final analysis). Table 3: percentage of animals per breed in the S1 File.

Run:  python table3_table5_compare.py      (needs numpy and scipy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy.stats import f_oneway

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "s1_file.csv", encoding="utf-8")))


def col(name, breed, sex=None):
    return [r[name] for r in rows if r["Breed"] == breed and (sex is None or r["Sex"] == sex)]


def num(name, breed, sex):
    return np.array([float(v) for v in col(name, breed, sex)])


# ------------------------------------------------------------------ Table 5
def measures(breed, sex):
    return {k: num(c, breed, sex) for k, c in [("HL", "Head_Length_cm"), ("HW", "Head_Width_cm"),
            ("WH", "Withers_Height_cm"), ("TP", "Thoracic_Perimeter_cm"), ("BL", "Body_Length_cm")]}


INDICES = [  # (label, formula, printed values: Landim M, Landim F, Pafúri M, Pafúri F as (mean, SD), p)
    ("Body (BL/TP)", lambda m: 100 * m["BL"] / m["TP"], [(99.9, 2.28), (99.5, 3.16), (99.8, 9.80), (99.7, 9.73)], 0.829),
    ("Cephalic (HW/HL)", lambda m: 100 * m["HW"] / m["HL"], [(64.6, 3.59), (64.1, 4.09), (63.9, 5.28), (64.1, 4.37)], 1.000),
    ("Thoracic (TP/WH)¹", lambda m: 100 * m["TP"] / m["WH"], [(114.1, 5.62), (114.1, 4.72), (115.0, 5.29), (114.8, 5.39)], 0.532),
    ("Proportionality (WH/BL)", lambda m: 100 * m["WH"] / m["BL"], [(89.7, 1.86), (87.7, 2.86), (88.2, 8.34), (87.2, 8.33)], 0.691),
    ("Lateral body (BL/HW)", lambda m: m["BL"] / m["HW"], [(6.1, 0.45), (6.1, 0.37), (6.1, 0.41), (6.0, 0.34)], 0.174),
    ("Anamorphosis (TP²/WH)", lambda m: m["TP"] ** 2 / m["WH"], [(77.4, 3.88), (76.4, 4.28), (78.5, 5.60), (78.3, 5.56)], 0.108),
    ("Pelvic (HW/HL)²", lambda m: 100 * m["HW"] / m["HL"], [(63.1, 4.21), (64.1, 3.89), (64.1, 4.20), (64.1, 4.18)], 0.948),
    ("Dactyl-thoracic (HW/TP)", lambda m: 100 * m["HW"] / m["TP"], [(17.5, 1.17), (16.5, 1.11), (16.5, 1.12), (16.4, 1.09)], 0.606),
    ("Dactyl-costal (HW/BL)", lambda m: 100 * m["HW"] / m["BL"], [(16.5, 1.20), (16.4, 1.10), (16.3, 1.14), (16.2, 1.04)], 0.392),
    ("Transverse pelvic (HW/WH)", lambda m: 100 * m["HW"] / m["WH"], [(19.0, 1.42), (18.9, 1.39), (19.0, 1.54), (18.9, 1.34)], 0.778),
    ("Longitudinal pelvic (HL/WH)", lambda m: 100 * m["HL"] / m["WH"], [(30.4, 2.30), (29.4, 2.02), (29.8, 2.18), (29.7, 2.08)], 0.396),
]
M = {(b, s): measures(b, s) for b in ("Landim", "Pafúri") for s in ("M", "F")}


def ms(x, dp):
    return f"{x.mean():.{dp}f} ± {x.std(ddof=1):.2f}"


def pr(v):
    return f"{v[0]} ± {v[1]:.2f}"


def bold_if(p, printed):
    s = f"{p:.3f}"
    return f"**{s}**" if p < 0.05 <= printed else s


print("Table 5, females\n")
print("| Index (formula) | Landim: paper | Landim: SI | Pafúri: paper | Pafúri: SI | p: paper | p: SI |")
print("|---|---|---|---|---|---|---|")
for label, f, (lm, lf, pm, pf), p in INDICES:
    a, b = f(M["Landim", "F"]), f(M["Pafúri", "F"])
    dp = 1 if lf[0] >= 10 else 2
    print(f"| {label} | {pr(lf)} | {ms(a, dp)} | {pr(pf)} | {ms(b, dp)} | {p:.3f} | {bold_if(f_oneway(a, b).pvalue, p)} |")

print("\nTable 5, males (n = 3 per breed in the S1 File)\n")
print("| Index | Landim: paper | Landim: SI | Pafúri: paper | Pafúri: SI |")
print("|---|---|---|---|---|")
for label, f, (lm, lf, pm, pf), p in INDICES:
    a, b = f(M["Landim", "M"]), f(M["Pafúri", "M"])
    dp = 1 if lm[0] >= 10 else 2
    print(f"| {label.split(' (')[0]} | {pr(lm)} | {ms(a, dp)} | {pr(pm)} | {ms(b, dp)} |")

# ------------------------------------------------------------------ Table 3
TABLE3 = [  # (trait, column, categories, printed Landim %, printed Pafúri %)
    ("Facial profile, convex", "Facial_Profile", ["Convex"], [57.9], [100]),
    ("Beard present", "Beard_Presence", ["Yes"], [24.0], [36.7]),
    ("Horn shape: straight / spiral / curved", "Horn_Shape", ["Straight", "Spiral", "Curved"], [36.8, 31.6, 31.6], [0, 82.4, 17.6]),
    ("Horn orientation: backward / upward / lateral", "Horn_Orientation", ["Curved backward", "Curved upward", "Lateral"],
     [36.8, 36.8, 26.3], [17.6, 0, 82.4]),
    ("Hair: short / medium / long", "Hair_Type", ["Short", "Medium", "Long"], [70, 25, 5], [60, 30, 10]),
    ("Apparent weight: heavy / intermediate / light", "Apparent_Weight", ["Heavy", "Intermediate", "Light"], [22, 50, 28], [38, 47, 15]),
    ("Coat pattern: uniform / spotted³", "Coat_Colour", ["uniform", "Spotted/Mixed"], [75, 25], [75, 25]),
    ("Ears: erect / pendulous", "Ear_Type", ["Erect", "Pendulous"], [100, 0], [0, 100]),
]


def pct(breed, column, cats):
    v = col(column, breed)
    out = []
    for c in cats:
        k = sum(x != "Spotted/Mixed" for x in v) if c == "uniform" else v.count(c)
        out.append(f"{100 * k / len(v):.1f}")
    return " / ".join(out)


def printed(p):
    return " / ".join(f"{x:g}" for x in p)


print("\nTable 3 (% of animals)\n")
print("| Trait | Landim: paper | Landim: SI | Pafúri: paper | Pafúri: SI |")
print("|---|---|---|---|---|")
for trait, column, cats, lp, pp in TABLE3:
    print(f"| {trait} | {printed(lp)} | {pct('Landim', column, cats)} | {printed(pp)} | {pct('Pafúri', column, cats)} |")
