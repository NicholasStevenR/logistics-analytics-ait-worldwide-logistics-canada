import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 1121
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
OUT = os.path.join(os.path.dirname(__file__), "chart_p2.png")
rng = np.random.default_rng(SEED)
months = list(range(1, 25)); xlabels = [f"M{m}" for m in months]
vol_base = np.linspace(490, 562, 24)
vol_noise = rng.normal(0, 8, 24)
volume = np.clip(vol_base + vol_noise, 460, 610).astype(int)
otd_base = np.linspace(91.0, 91.6, 24)
otd_noise = rng.normal(0, 0.22, 24)
otd = otd_base + otd_noise
otd[5] = 88.0; otd[17] = 88.6
THRESHOLD = 90.0

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
x = np.array(months)
trend = np.poly1d(np.polyfit(x, volume, 1))
ax1.bar(months, volume, color=NAVY, alpha=0.75, width=0.7, label="Monthly Volume")
ax1.plot(months, trend(x), color=AMBER, linewidth=2, linestyle='--', label="+3.0/mo trend")
ax1.set_title("Monthly Global Air Freight Shipment Volume", fontsize=10, fontweight='bold', color=NAVY)
ax1.set_xlabel("Month", fontsize=8, color=SLATE); ax1.set_ylabel("Shipments", fontsize=8, color=SLATE)
ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
ax1.legend(fontsize=7); ax1.grid(axis='y', linestyle='--', alpha=0.4)
ax2.plot(months, otd, color=TEAL, linewidth=2, marker='o', markersize=3, label="OTD %")
ax2.axhline(THRESHOLD, color=RED, linewidth=1.4, linestyle='--', label="90% Threshold")
ax2.annotate("Jun Y1\n88.0%", xy=(6, 88.0), xytext=(8, 87.7),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5, fontweight='bold')
ax2.annotate("Jun Y2\n88.6%", xy=(18, 88.6), xytext=(15, 88.3),
             arrowprops=dict(arrowstyle='->', color=AMBER), color=AMBER, fontsize=7.5, fontweight='bold')
ax2.set_title("Monthly OTD Performance vs. 90% Threshold", fontsize=10, fontweight='bold', color=NAVY)
ax2.set_xlabel("Month", fontsize=8, color=SLATE); ax2.set_ylabel("OTD (%)", fontsize=8, color=SLATE)
ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7)
ax2.set_ylim(86.5, 93.0); ax2.legend(fontsize=7); ax2.grid(axis='y', linestyle='--', alpha=0.4)
plt.suptitle("AIT Worldwide Logistics Canada -- Global Air Freight Volume & OTD Performance", fontsize=11, fontweight='bold', color=NAVY, y=1.01)
plt.tight_layout(); plt.savefig(OUT, dpi=150, bbox_inches='tight'); plt.close()
print(f"Saved: {OUT}")
