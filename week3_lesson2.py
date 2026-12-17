# Error Handling with try/except
# in reality many files missing, renamed or contain a typo.
# so without protection, python crashes immediately with a traceback
# so the try/except block lets a script catch a known error and report a clear message instead of crashing

import json

try:
    with open("missing_plan.json", "r", encoding="utf-8") as f:
        plan = json.load(f)
except FileNotFoundError:
    print("ERROR: file not found.")
"""
in the except we can handle different clinical file problems:
1. FileNotFoundError : when the file doesnt exist or has a typo in its name
2. ValueError: You asked Python to convert text into a decimal number using float(...), and the text isn't actually a number
3. json.JSONDecodeError: a json file is cut off or has a missing comma/brace
4. ZeroDivisionError: when a folmula is divided by 0 (eg an uncalibrated baseline or 0.0 activity)
"""
import csv

with open("linac_daily_qa.csv", "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            output = float(row["output_cgy"])
            print(f"{row['date']}: {output:.1f} cGy")
        except ValueError:
            print(f"WARNING: Skipping bad reading on {row['date']} ('{row['output_cgy']}')")

#vectorized math with NumPy Arrays 
# NumPy array (np.array) arithmetic applies to every element at once (no for loop needed)
import numpy as np

# 5 daily linac output readings in cGy
readings_cgy = np.array([100.3, 102.4, 99.8, 101.2, 97.6])
baseline_cgy = 100.0

# Percentage deviation for ALL 5 days in a single line
deviations_pct = 100.0 * (readings_cgy - baseline_cgy) / baseline_cgy

print("Deviations (%):", np.round(deviations_pct, 2))
print(f"Mean output: {np.mean(readings_cgy):.2f} cGy")
print(f"Std dev:     {np.std(readings_cgy):.2f} cGy")
print(f"Min / Max:   {np.min(readings_cgy):.1f} / {np.max(readings_cgy):.1f} cGy")

"""
np.mean(arr) - average output or dose
np.std(arr) - standard deviation
np.min(arr)/np.max(arr) - minimum and maximum dose
np.exp(...) - vectorized radioactive decay across an entire array of times or isotopes
np.linspace(start, stop, num) - generates evenly spaced depths or time points 
    for example: np.linspace(0, 20, 5) -> [0., 5., 10., 15., 20.] cm
"""
#Boolean filtering (masking)
# NumPy lets you filter an array with a condition wight inside square brackets (without running the for loop): 
# Pull out only the days exceeding +/- 2.0% tolerance
out_of_tol = readings_cgy[np.abs(deviations_pct) > 2.0]
print("Days outside +/-2%:", out_of_tol)

#Exercise 1: Safe JSON loader (try/except)
import json

try:
    with open("backup_oar_limits.json", "r", encoding="utf-8") as f:
        backup = json.load(f)
    print("Loaded backup_oar_limits.json")
except FileNotFoundError:
    print("Error: file not found")
    with open("oar_tolerance.json", "r", encoding="utf-8") as f:
        oar = json.load(f)
    print("file found")

#Excercise 2: vectorized inverse square low (NumPy):
import numpy as np

distances_cm = np.array([80.0, 90.0, 100.0, 110.0, 120.0])
ref_rate = 600.0
ref_dist = 100.0

rate = ref_rate * (ref_dist / distances_cm) ** 2

print("the rate (MU/min):", np.round(rate, 1))

#Exercise 3: Multi-day lincal QA statistics and filtering
qa_outputs = np.array([100.1, 100.5, 99.7, 102.6, 100.2, 97.4, 100.0])
baseline = 100.0

deviations_pct = 100.0 * (qa_outputs - baseline) / baseline

print("deviations (%):", np.round(deviations_pct, 3))
print(f"mean output: {np.mean(qa_outputs):.2f} cGy")
print(f"standard dev: {np.std(qa_outputs):.2f} cGy")

out_of_tolerance = qa_outputs[np.abs(deviations_pct) > 2.0]
print("out of tolerance:", out_of_tolerance)