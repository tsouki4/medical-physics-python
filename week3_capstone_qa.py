import csv
import json
import numpy as np
import matplotlib.pyplot as plt

# 1. Create machine config JSON
config = {
    "machine": "Elekta Versa HD",
    "energy": "6 MV",
    "baseline_cgy": 100.0,
    "tolerance_pct": 2.0,
}
with open("qa_config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, indent=4)

# 2. Create 10-day QA CSV log with two corrupted rows
daily_logs = [
    {"day": "D1", "output_cgy": "100.1"},
    {"day": "D2", "output_cgy": "99.7"},
    {"day": "D3", "output_cgy": "102.4"},
    {"day": "D4", "output_cgy": "ERR"},     # Corrupted
    {"day": "D5", "output_cgy": "100.3"},
    {"day": "D6", "output_cgy": "99.9"},
    {"day": "D7", "output_cgy": "97.6"},
    {"day": "D8", "output_cgy": "N/A"},     # Corrupted
    {"day": "D9", "output_cgy": "100.2"},
    {"day": "D10", "output_cgy": "100.6"},
]
with open("linac_10day_qa.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["day", "output_cgy"])
    writer.writeheader()
    writer.writerows(daily_logs)

with open("qa_config.json","r", encoding="utf-8") as f:
    qa_config = json.load(f)
    baseline = qa_config["baseline_cgy"]
    tol_pct = qa_config["tolerance_pct"]
    upper_cgy = baseline * (1 + tol_pct / 100)
    lower_cgy = baseline * (1 - tol_pct / 100)

with open("linac_10day_qa.csv","r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    days = []
    outputs = []
    for row in reader:
        try:
            value = float(row["output_cgy"])
            days.append(row["day"]) #giati??
            outputs.append(value) #giati??
        except ValueError:
            print(f"WARNING: skipping bad reading on {row['day']} ({row['output_cgy']})")

days_arr = np.array(days)
outputs_arr = np.array(outputs)
mean_cgy = np.mean(outputs_arr)
std_cgy = np.std(outputs_arr)
dev_pct = 100.0 * (outputs_arr - baseline) / baseline
mask = np.abs(dev_pct) > tol_pct
flagged_days = days_arr[mask]
flagged_outputs = outputs_arr[mask]

print("--------SUMMARY---------")
print(f"the total valid days are: {len(days_arr)} out of total {len(daily_logs)}")
print(f"mean: {mean_cgy:.2f}")
print(f"std dev: {std_cgy:.2f}")
print(f"flagged days: {flagged_days} --> {flagged_outputs}")