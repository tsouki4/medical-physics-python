#--- The with open (...) context manager---
# with open (...) --> opens a file on disk and close it automatically even if an eror occurs mid-script
# with open("filename.txt", mode="r", encoding="utf-8") as file:
    # Everything indented here can read from or write to `file`
#    content = file.read()
# mode: "r": read an existing file
# mode: "w": write a new file
# mode: "a": append to the end of an existing file --> adds new rows without erasing old records

#---CSV (Comma-Separated Values) files---
#csv.DictWriter: write CSV
#csv.DictReader: read CSV
#Always pass newline="" when opening CSV files

#                    ---Write CSV csv.DictWriter---
'''
import csv

daily_readings = [
    {"date": "2026-12-14", "energy": "6MV", "output_cgy": 100.3, "status": "PASS"},
    {"date": "2026-12-15", "energy": "6MV", "output_cgy": 102.4, "status": "WARNING"},
    {"date": "2026-12-16", "energy": "6MV", "output_cgy": 99.8, "status": "PASS"},
]

columns = ["date", "energy", "output_cgy", "status"]

with open("linac_daily_qa.csv", mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()          # Writes the top header row: date,energy,output_cgy,status
    writer.writerows(daily_readings)  # Writes all dictionary rows at once

#                    ---Reading CSV csv.DictReader---

with open("linac_daily_qa.csv", mode="r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        output = float(row["output_cgy"])  # Convert string -> float!
        print(f"{row['date']} ({row['energy']}): {output:.1f} cGy --> {row['status']}")

#                    ---Write JSON (JavaScript Object Notation) json.dump---
import json

machine_config = {
    "linac_model": "Elekta Versa HD",
    "baseline_cgy": 100.0,
    "calibration_factors": {
        "6MV": 1.002,
        "10MV": 0.998,
        "15MV": 1.005,
    },
    "tolerances_pct": {"warning": 2.0, "fail": 3.0},
}

with open("versa_hd_config.json", mode="w", encoding="utf-8") as f:
    json.dump(machine_config, f, indent=4)  # indent=4 formats it cleanly for humans

#                    ---Loading JSON json.load---
#Unlike CSV, json.load() automatically preserves floats, integers, lists, and nested dictionaries

with open("versa_hd_config.json", mode="r", encoding="utf-8") as f:
    loaded_config = json.load(f)

factor_10mv = loaded_config["calibration_factors"]["10MV"]
print(f"Loaded {loaded_config['linac_model']} 10MV factor: {factor_10mv}")
'''
#Exercise 1: export isotope inventory to CSV
import csv
vials = [
    {"vial_id": "V-101", "isotope": "F-18", "activity_mbq": 850.0},
    {"vial_id": "V-102", "isotope": "Tc-99m", "activity_mbq": 1200.0},
    {"vial_id": "V-103", "isotope": "Lu-177", "activity_mbq": 7400.0},
]
columns = ["vial_id", "isotope", "activity_mbq"]
with open("vial_inventory.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    writer.writerows(vials)

#Exercise 2: read and sum total acitivity from CSV
with open("vial_inventory.csv","r", newline="", encoding="utf-8" ) as f:
    reader = csv.DictReader(f)
    total_mbq = 0
    for row in reader:
        activity = float(row["activity_mbq"])
        total_mbq += activity
        print(f"{row['vial_id']} ({row['isotope']}): {activity:.1f} MBq")
print(f"Total inventory activity: {total_mbq:.1f}")

#Exercise 3: save and reload OAR tolerance limits in JSON
import json

oar_limits_gy = {
    "Bowel Bag": 45.0,
    "Bladder": 50.0,
    "Rectum": 50.0,
    "Femoral Heads": 45.0,
}

with open("oar_tolerance.json", "w", encoding="utf-8") as f:
    json.dump(oar_limits_gy, f, indent=4)

with open("oar_tolerance.json", "r", encoding="utf-8") as f:
    loaded_limits = json.load(f)
print(f"in the Bowel Bag the limit is: {loaded_limits['Bowel Bag']:.1f} Gy")
