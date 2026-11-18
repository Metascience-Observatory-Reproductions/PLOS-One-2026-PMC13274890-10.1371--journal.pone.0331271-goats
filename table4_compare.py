"""Table 4 as printed vs the same statistics recomputed (a) from the S1 File and (b) from the RNG recipe.

(a) S1 File: s1_file.csv, females only (Table 4's columns are headed "Female").
(b) RNG: np.random.seed(42); np.random.normal(mean, sd, n) with Table 4's own (mean, sd), in the
    stream order of replay.py. The last three animals of each breed are the males, so the females are
    the first 74 Landim and 57 Pafúri draws. Statistics use the exact (unrounded) draws.
p-values are one-way ANOVA (two groups) between Landim and Pafúri.

Run:  python table4_compare.py      (needs numpy and scipy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy.stats import f_oneway

HERE = Path(__file__).resolve().parent
N = {"Landim": 77, "Pafúri": 60}
NF = {"Landim": 74, "Pafúri": 57}
TRAITS = ["Head_Length_cm", "Head_Width_cm", "Ear_Length_cm", "Horn_Length_cm",
          "Withers_Height_cm", "Thoracic_Perimeter_cm", "Body_Length_cm"]
TABLE4 = {
    "Landim": [(17.3, 0.65), (11.1, 0.57), (13.1, 0.52), (19.2, 0.83), (58.7, 1.20), (66.9, 1.25), (67.3, 1.73)],
    "Pafúri": [(17.4, 0.75), (11.2, 0.59), (13.2, 0.49), (19.0, 0.80), (58.5, 1.66), (67.2, 2.27), (67.1, 6.11)],
}
P_PAPER = [0.856, 0.894, 0.900, 0.856, 0.946, 0.924, 0.972]

rows = list(csv.DictReader(open(HERE / "s1_file.csv", encoding="utf-8")))
np.random.seed(42)
rng = {b: {} for b in N}
for breed in ("Landim", "Pafúri"):
    for t, (m, s) in zip(TRAITS, TABLE4[breed]):
        rng[breed][t] = np.random.normal(m, s, N[breed])

def s1(breed, t):
    return np.array([float(r[t]) for r in rows if r["Breed"] == breed and r["Sex"] == "F"])

def ms(x):
    return f"{x.mean():.2f} ± {x.std(ddof=1):.2f}"

print("| Trait | Table 4 Landim | Table 4 Pafúri | p (paper) | S1 File Landim | S1 File Pafúri | p (S1 File) "
      "| RNG Landim | RNG Pafúri | p (RNG) |")
print("|---|---|---|---|---|---|---|---|---|---|")
for i, t in enumerate(TRAITS):
    (lm, ls), (pm, ps) = TABLE4["Landim"][i], TABLE4["Pafúri"][i]
    a, b = s1("Landim", t), s1("Pafúri", t)
    ra, rb = rng["Landim"][t][:NF["Landim"]], rng["Pafúri"][t][:NF["Pafúri"]]
    print(f"| {t} | {lm} ± {ls:.2f} | {pm} ± {ps:.2f} | {P_PAPER[i]:.3f} | {ms(a)} | {ms(b)} | {f_oneway(a, b).pvalue:.3f} "
          f"| {ms(ra)} | {ms(rb)} | {f_oneway(ra, rb).pvalue:.3f} |")

# p-values implied by Table 4's own female mean, SD and n (74, 57). Each printed mean may be off
# by up to 0.05, so the difference between the breed means is uncertain by up to 0.1.
from scipy.stats import ttest_ind_from_stats

print("\n| Trait | p (paper) | p from Table 4's own mean, SD, n | attainable range given rounding |")
print("|---|---|---|---|")
for i, t in enumerate(TRAITS):
    (lm, ls), (pm, ps) = TABLE4["Landim"][i], TABLE4["Pafúri"][i]
    def p(d):
        return ttest_ind_from_stats(0, ls, NF["Landim"], d, ps, NF["Pafúri"]).pvalue
    d = abs(pm - lm)
    lo, hi = p(d + 0.1), p(max(d - 0.1, 0))
    flag = "" if lo <= P_PAPER[i] <= hi else " (paper outside range)"
    print(f"| {t} | {P_PAPER[i]:.3f} | {p(d):.3f} | {lo:.3f}–{hi:.3f}{flag} |")
