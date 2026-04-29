import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 1120
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
OUT = os.path.join(os.path.dirname(__file__), "chart_p1.png")
rng = np.random.default_rng(SEED)
months = list(range(1, 25)); xlabels = [f"M{m}" for m in months]
base_f = np.linspace(4.5, 4.0, 24)
noise_f = rng.normal(0, 0.18, 24)
claim_rate = np.clip(base_f + noise_f, 3.0, 5.8)
claim_rate[10] = 5.4; claim_rate[22] = 5.0
modes = ["Air", "LCL Ocean", "FCL Ocean", "Road"]
y1 = [0.69, 0.64, 0.41, 0.52]; y2 = [0.65, 0.59, 0.44, 0.56]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.plot(months, claim_rate, color=TEAL, linewidth=2, marker='o', markersize=3, label="Claim Rate %")
ax1.annotate("Nov Y1\n5.4%", xy=(11, 5.4), xytext=(13, 5.6),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5, fontweight='bold')
ax1.annotate("Nov Y2\n5.0%", xy=(23, 5.0), xytext=(20, 5.2),
             arrowprops=dict(arrowstyle='->', color=AMBER), color=AMBER, fontsize=7.5, fontweight='bold')
ax1.set_title("Monthly Cargo Claim Rate Over 24 Months", fontsize=10, fontweight='bold', color=NAVY)
ax1.set_xlabel("Month", fontsize=8, color=SLATE); ax1.set_ylabel("Claim Rate (%)", fontsize=8, color=SLATE)
ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
ax1.legend(fontsize=7); ax1.grid(axis='y', linestyle='--', alpha=0.4)
x2 = np.arange(len(modes)); w2 = 0.32
bars1 = ax2.bar(x2-w2/2, y1, w2, label="Year 1", color=NAVY, alpha=0.85)
bars2 = ax2.bar(x2+w2/2, y2, w2, label="Year 2", color=TEAL, alpha=0.85)
ax2.axhline(0.65, color=RED, linewidth=1.4, linestyle='--', label="0.65 Threshold")
ax2.set_title("Loss Ratio by Transport Mode: Y1 vs. Y2", fontsize=10, fontweight='bold', color=NAVY)
ax2.set_xlabel("Transport Mode", fontsize=8, color=SLATE); ax2.set_ylabel("Loss Ratio", fontsize=8, color=SLATE)
ax2.set_xticks(x2); ax2.set_xticklabels(modes, fontsize=8)
ax2.set_ylim(0, 0.85); ax2.legend(fontsize=7); ax2.grid(axis='y', linestyle='--', alpha=0.4)
for bar, v in zip(bars1, y1):
    ax2.text(bar.get_x()+bar.get_width()/2, v+0.01, f"{v:.2f}", ha='center', fontsize=7, color=NAVY)
for bar, v in zip(bars2, y2):
    ax2.text(bar.get_x()+bar.get_width()/2, v+0.01, f"{v:.2f}", ha='center', fontsize=7, color=TEAL)
plt.suptitle("AIT Worldwide Logistics Canada -- Cargo Insurance Claim Rate & Loss Ratio (Pre-Holiday)", fontsize=11, fontweight='bold', color=NAVY, y=1.01)
plt.tight_layout(); plt.savefig(OUT, dpi=150, bbox_inches='tight'); plt.close()
print(f"Saved: {OUT}")
