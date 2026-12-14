#Conditionals & Logical Operators 
#comparison operators:
#1. equal to: == (checks if two values are equal)
#2. not equal to: !=
#3. less than/ less than or equal to: </<=
#4. greater than/ greater than or equal to: >/>=
#logical operators:
#and -> true (only id both sides are true)
#or -> true (if at least one side is true)
#not -> reverses true to false

#EXERCISE 1
# Daily Linac Output QA Check (AAPM TG-142 style)
measured_output_cgy = 102.4
reference_output_cgy = 100.0
interlock_ok = True

# Calculate percentage deviation and its absolute magnitude
deviation_pct = ((measured_output_cgy - reference_output_cgy) / reference_output_cgy) * 100
abs_deviation = abs(deviation_pct)  # abs() returns absolute value

print(f"Output deviation: {deviation_pct:+.2f}%")  # :+.2f forces a + or - sign

# Evaluate tolerance tiers
if not interlock_ok:
    print("STOP: Machine interlock active. Do not treat.")
elif abs_deviation <= 2.0:
    print("PASS: Output within daily ±2.0% tolerance.")
elif abs_deviation <= 3.0:
    print("WARNING: Output between 2.0% and 3.0%. Notify medical physicist.")
else:
    print("FAIL: Output exceeds ±3.0% action level. Hold clinical treatments.")

#EXERCISE 2
#Spinal cord OAR constraint
cord_dmax_gy = 46.2
cord_limit_gy = 45.0
if cord_dmax_gy <= cord_limit_gy:
    print("contraints met")
else:
    excess = cord_dmax_gy - cord_limit_gy
    print(f"constraint exceeded by: {excess:.2f} Gy")

#EXERCISE 3
#Patient - specific VMAT QA
gamma_pass_pct = 96.4
point_dose_diff_pct = 3.2
if gamma_pass_pct >= 95 and point_dose_diff_pct <=3:
    print("VMAT QA passed")
else:
    print("VMAT QA failed")

#EXERCISE 4
#Brachytherapy Source decay & exchange alert
current_activity_ci = 3.8
source_age_days = 95
if current_activity_ci <4 or source_age_days > 90:
    print("schedule Ir-192 source exchange")
else:
    print("ource acceptable for treatment")