# Plotting a daily linac QA trend with tolerance lines
'''
plt.plot(x,y) -> connects the points with a line
plt.axhline() -> draws a flat horizontal line straight across the entire chart at single y-value
plt.title
plt.xlabel
plt.ylabel
plt.ylim
plt.grid
plt.scatter() -> draw individual inconnected dots
plt.legend()
plt.tight_layout() -> automatically adjusts margins so axis labels don't get clipped
plt.savefig("__ . png", dpi=150) -> must come before plt.show() bevause the plt.show() clears the figure when close the popup window
plt.show()
'''
'''
import numpy as np
import matplotlib.pyplot as plt

days = np.array(["Day 1", "Day 2", "Day 3", "Day 5", "Day 6", "Day 7"])
outputs_cgy = np.array([100.2, 99.8, 102.5, 100.1, 97.3, 100.4])

plt.figure(figsize=(8, 4.5))

# Plot measured daily outputs
plt.plot(days, outputs_cgy, marker="o", color="steelblue", linewidth=2, label="Daily Output")

# Reference & TG-142 tolerance lines
plt.axhline(100.0, color="green", linestyle="-", linewidth=1, label="Baseline (100.0 cGy)")
plt.axhline(102.0, color="red", linestyle="--", linewidth=1, label="±2% Tolerance")
plt.axhline(98.0, color="red", linestyle="--", linewidth=1)  # No label so legend isn't duplicated

# Formatting
plt.title("Weekly Linac Daily Output QA (6 MV)")
plt.xlabel("Day")
plt.ylabel("Output (cGy)")
plt.ylim(96.0, 104.0)
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend()
plt.tight_layout()

# Save to disk AND display on screen
plt.savefig("weekly_qa_trend.png", dpi=150)
plt.show()
'''

# Plotting multiple curves on one graph (PDD Curves)
# when comparing beam energies (6MV vs 18MV) -> just call plt.plot() twice

#Exercise 1 - Highlight out of tolerance points on the QA chart
import numpy as np
import matplotlib.pyplot as plt

days = np.array(["Day 1", "Day 2", "Day 3", "Day 5", "Day 6", "Day 7"])
outputs_cgy = np.array([100.2, 99.8, 102.5, 100.1, 97.3, 100.4])
baseline = 100.0

dev_pct = 100 * (outputs_cgy - baseline) / baseline
mask = np.abs(dev_pct) > 2.0
flagged_days = days[mask]
flagged_outputs = outputs_cgy[mask]

plt.figure(figsize=(8, 4.5))

# 1. Full daily trend line + baseline/tolerance lines
plt.plot(days, outputs_cgy, marker="o", color="steelblue", linewidth=2, label="Daily Output")
plt.axhline(100.0, color="green", linestyle="-", linewidth=1, label="Baseline (100.0 cGy)")
plt.axhline(102.0, color="red", linestyle="--", linewidth=1, label="±2% Tolerance")
plt.axhline(98.0, color="red", linestyle="--", linewidth=1)
# 2. Highlight failing points on top
plt.scatter(flagged_days, flagged_outputs, color="red", s=90, zorder=5, label="Out of Tolerance")
# 3. Labels, limits, legend, save & show
plt.title("Out of tolerance days")
plt.xlabel("Days")
plt.ylabel("Output (cGy)")
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend()
plt.savefig("qa_trend_flagged.png", dpi=150)
plt.show()

#Exercise 2 - PDD curve comparison & vertical reference line:
import numpy as np
import matplotlib.pyplot as plt

depths_cm = np.array([0.0, 1.5, 3.0, 5.0, 10.0, 15.0, 20.0])
pdd_6mv = np.array([15.0, 100.0, 94.0, 86.0, 67.0, 50.0, 38.0])
pdd_18mv = np.array([10.0, 88.0, 100.0, 95.0, 79.0, 64.0, 52.0])

plt.figure(figsize=(8, 4.5))
plt.plot(depths_cm, pdd_6mv, marker="o", label="6 MV (dmax ≈ 1.5 cm)")
plt.plot(depths_cm, pdd_18mv, marker="s", label="18 MV (dmax ≈ 3.0 cm)")
plt.axvline(10.0, color="gray", linestyle="--", label="10cm Ref depth")
plt.title("Photon Percent Depth Dose (PDD) Comparison")
plt.xlabel("Depth in Water (cm)")
plt.ylabel("Relative Dose (%)")
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("pdd_comparison.png")
plt.show()