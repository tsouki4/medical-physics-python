#Dictionaries ({key: value})
# Isotope half-lives in days
half_lives_days = {
    "I-131": 8.0252,
    "Ir-192": 73.83,
    "Co-60": 1925.2,
    "Lu-177": 6.647,
}

# Look up a value using its key inside square brackets [...]
print(f"Ir-192 half-life: {half_lives_days['Ir-192']} days")

# Add a new key-value pair or update an existing one
half_lives_days["Y-90"] = 2.67

#if i search a isotope that isnt in the dictionary, python raises a keyerror.
#to prevent this, we use: 1. if "Ir-192" in half_lives_days: return None .get(key, default): half_lives_days.get("Tc-99m", None) returns None instead of crashing.

#Looping through a dictionary --> (.items()) [like enumerate()].
#the .items() gives (key, value)
oar_limits_gy = {
    "Spinal Cord": 45.0,
    "Brainstem": 54.0,
    "Parotid Mean": 26.0,
    "Optic Nerve": 55.0,
}

for organ, limit_gy in oar_limits_gy.items():
    print(f"{organ}: max constraint = {limit_gy:.1f} Gy")

#combining a dictionary with the decay function
import math

half_lives_days = {
    "I-131": 8.0252,
    "Ir-192": 73.83,
    "Lu-177": 6.647,
}

def calculate_activity(initial_mbq, isotope, elapsed_days, isotope_db):
    """Look up isotope half-life from a dictionary and compute remaining activity."""
    if isotope not in isotope_db:
        return None
    half_life = isotope_db[isotope]
    return initial_mbq * math.exp(-math.log(2) * elapsed_days / half_life)


rem_act = calculate_activity(500.0, "Lu-177", 14, half_lives_days)
print(f"Remaining Lu-177 after 14 days: {rem_act:.2f} MBq")

#Exercise 1 - Tissue alpha/beta ratio lookup
alpha_beta_ratios = {
    "Tumor": 10.0,
    "Spinal cord": 2.0,
    "Prostate": 1.5,
    "Late Normal": 3.0
}
print(f"ratio for prostate: {alpha_beta_ratios['Prostate']}")
alpha_beta_ratios["Breast"] = 4.0

#Exercise 2 - OAR Plan evaluation Loop
planned_doses_gy = {
    "Spinal Cord": 46.5,
    "Brainstem": 51.0,
    "Optic Nerve": 56.2
}
for organ, dose_gy in planned_doses_gy.items():
    limit_gy = oar_limits_gy[organ] # Updates limit_gy for the current organ!
    if dose_gy <= limit_gy:
        print(f"{organ}: PASS")
    else:   
        print(f"{organ}: EXCEEDED")

#Exercise 3 - Linac Energy Calibration Factors (Function + Dictionary)
calibration_factors = {
    "6MV": 1.002,
    "10MV": 0.996,
    "15MV": 1.008
}
def corrected_dose(raw_dose_cgy, energy, cal_factors):
    """Look on the enegy in cal factors and gives the corrected dose"""
    if energy not in cal_factors: 
        return None
    factor = cal_factors[energy]
    return raw_dose_cgy*factor
        
dose = corrected_dose(200.0, "10MV",calibration_factors)
print(f"the corrected dose for 10MV is {dose:.3f} cGy")

#Exercise 4 - Brachytherapy source strength & Dwell time calculator
source_activities_gbq = {
    "SRC-01": 370.0,
    "SRC-02": 296.0,
    "SRC-03": 185.0,
}
def adjusted_dwell_s(ref_dwell_s, source_id, activity_db, ref_activity_gbq=370.0):
    if source_id not in activity_db:
        return None
    current_activity = activity_db[source_id]
    adjusted_time = ref_dwell_s * (ref_activity_gbq / current_activity)
    return adjusted_time

time = adjusted_dwell_s(45.0, "SRC-03", source_activities_gbq)
print(f"The Dwell time for SRC-03 is {time:.1f}")

#Exercise 5 - Multi-isotope radiopharmacy decay check
half_lives_hours = {
    "F-18": 1.83,
    "Tc-99m": 6.01,
    "Ga-68": 1.13,
}

morning_vials_mbq = {
    "F-18": 850.0,
    "Tc-99m": 1200.0,
    "Ga-68": 400.0,
}


def calculate_remaining_mbq(initial_mbq, isotope, time, half_life_db):
    if isotope not in half_life_db:
        return None
    half_life = half_life_db[isotope]
    remaining = initial_mbq * math.exp(-math.log(2) * time / half_life)
    return remaining


for isotope, initial_mbq in morning_vials_mbq.items():
    activity = calculate_remaining_mbq(initial_mbq, isotope, 6.0, half_lives_hours)
    print(f"{isotope} after 6hrs the activity is: {activity:.1f} MBq")