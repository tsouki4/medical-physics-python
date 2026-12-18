#CSV Linac QA Log Analyzer
import csv
import numpy as np

sample_logs = [
    {"day": "Day 1", "output_cgy": "100.2"},
    {"day": "Day 2", "output_cgy": "99.8"},
    {"day": "Day 3", "output_cgy": "102.5"},
    {"day": "Day 4", "output_cgy": "N/A"},    # Corrupted reading!
    {"day": "Day 5", "output_cgy": "100.1"},
    {"day": "Day 6", "output_cgy": "97.3"},
    {"day": "Day 7", "output_cgy": "100.4"},
]

with open("weekly_qa_log.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["day", "output_cgy"])
    writer.writeheader()
    writer.writerows(sample_logs)

days = []
outputs = []

with open("weekly_qa_log.csv", "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            value = float(row["output_cgy"])
            days.append(row["day"])
            outputs.append(value)
        except ValueError:
            print(f"WARNING: skipping {row['day']} (invalid reading '{row['output_cgy']}')")

days_arr = np.array(days)
outputs_arr = np.array(outputs)

baseline = 100.0
mean_cgy = np.mean(outputs_arr)
std_cgy = np.std(outputs_arr)
dev_pct = 100.0 * (outputs_arr - baseline) / baseline
print(f"Vlid days loaded: {len(days_arr)}")
print(f"Mean: {mean_cgy:.2f} cGy")
print(f"Standard Dev: {std_cgy:.2f} cGy")

mask = np.abs(dev_pct) > 2.0 
flagged_days = days_arr[mask]
flagged_outputs = outputs_arr[mask]
print(f"flagged days: {flagged_days} -> {flagged_outputs}")