#!/usr/bin/env python3
"""Redraw the label-efficiency figure from labeleff_summary.csv (no GPU, no retraining).

Usage:  python plot_label_efficiency.py labeleff_summary.csv Fig4
Writes  Fig4.pdf (vector) and Fig4.png (600 dpi), 174 mm wide, letters-only panel labels.
Columns used: encoder, method, n, gain, gain_sd  (n = '5','10','20','40','80','all').
"""
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

csv = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else "Fig4"
summ = pd.read_csv(csv, dtype={"n": str})
need = {"encoder", "method", "n", "gain", "gain_sd"}
if need - set(summ.columns):
    raise SystemExit(f"Missing columns {sorted(need - set(summ.columns))}; found {list(summ.columns)}")

plt.rcParams.update({"pdf.fonttype": 42, "font.family": "DejaVu Sans", "figure.facecolor": "white", "savefig.facecolor": "white"})
SIZES = [5, 10, 20, 40, 80]
fig, axes = plt.subplots(1, 2, figsize=(6.85, 3.0), sharey=True)
for letter, ax, enc in zip("ab", axes, ["EyeCLIP", "RETFound"]):
    for head, mk in [("Nearest Centroid", "o"), ("Linear Probe", "s")]:
        g = summ[(summ.encoder == enc) & (summ.method == head)]
        if g.empty:
            continue
        g = g.set_index("n")
        xv = [x for x in SIZES if str(x) in g.index]
        ax.errorbar(xv, [g.loc[str(x), "gain"] for x in xv], yerr=[g.loc[str(x), "gain_sd"] for x in xv],
                    marker=mk, capsize=3, ms=4, lw=1.2, label=head)
        if "all" in g.index:
            ax.axhline(g.loc["all", "gain"], ls=":", lw=1, color=ax.lines[-1].get_color())
    zs = summ[(summ.encoder == enc) & (summ.method == "Zero-Shot")]
    if not zs.empty:
        ax.axhline(zs.gain.iloc[0], ls="--", color="grey", lw=1, label="Zero-Shot (no labels)")
    ax.axhline(0, color="black", lw=0.6)
    ax.set_xscale("log", base=2)
    ax.set_xticks(SIZES)
    ax.set_xticklabels([str(x) for x in SIZES])
    ax.minorticks_off()
    ax.set_xlabel("Labelled training patients per class", fontsize=8)
    ax.tick_params(labelsize=8)
    ax.set_title(f"({letter})", loc="left", fontsize=9)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
axes[0].set_ylabel("AUC gain from CLAHE (CLAHE minus raw)", fontsize=8)
h, l = axes[0].get_legend_handles_labels()          # entries come from panel (a), shown in the empty space of panel (b)
axes[1].legend(h, l, fontsize=7.5, frameon=False, loc="center right")
fig.tight_layout()
fig.savefig(out + ".pdf", bbox_inches="tight")
fig.savefig(out + ".png", dpi=600, bbox_inches="tight")
print("saved", out + ".pdf and", out + ".png")
