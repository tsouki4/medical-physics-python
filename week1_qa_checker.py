#Daily Linac Output & Symmetry QA checker
#Reviewing 10 days of morning QA Linac measurements (in cGy, where the nominal baseline is 100.0 cGy), collected on an Elekta.
#The script needs to evaluate each day's output deviation against AAPM TG-142 style tolerances and generate clinical summary report.

reference_output_cgy = 100.0
daily_readings_cgy = [100.4, 99.2, 101.8, 102.3, 98.5, 100.0, 96.8, 101.1, 102.7, 99.7]

pass_count = 0
warning_count = 0
fail_count = 0
total_deviation_pct = 0.0

for day, reading in enumerate(daily_readings_cgy, start=1):
    deviation_pct = 100 * (reading - reference_output_cgy)/reference_output_cgy
    abs_dev = abs(deviation_pct)
    total_deviation_pct += deviation_pct
    if abs_dev <= 2.0:
        print(f"Day {day:2d}: {reading:.1f} cGy ({deviation_pct:+.2f}%) --> pass")
        pass_count += 1
    elif abs_dev <= 3.0:
        print(f"Day {day:2d}: {reading:.1f} cGy ({deviation_pct:+.2f}%) --> warning")
        warning_count += 1
    else:
        print(f"Day {day:2d}: {reading:.1f} cGy ({deviation_pct:+.2f}%) --> fail")
        fail_count += 1

print("\n--- 10-Day QA Summary ---")

print(f"Checked {len(daily_readings_cgy)} days")
print(f"PASS: {pass_count}, WARNING: {warning_count}, FAIL: {fail_count}")
mean_dev = total_deviation_pct/len(daily_readings_cgy)
print(f"the mean signed deviation is: {mean_dev:+.2f}")

if fail_count > 0:
    print("ACTION REQUIRED: Machine had out-of-tolerance days.")
else:
    print("STATUS: Machine cleared for routine clinical operation.")