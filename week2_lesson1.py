#Python Function (def and return)
import math


def calculate_activity(initial_activity_mbq, half_life_days, elapsed_days):
    """Calculate remaining radioactive activity after elapsed time.""" # with "" derscibe what it calculates
    decay_constant = math.log(2) / half_life_days
    remaining_activity = initial_activity_mbq * math.exp(-decay_constant * elapsed_days)
    return remaining_activity

#example 1 - I-131
i131_activity = calculate_activity(0.67, 8.0252, 3)
print(f"I-131 activity after 3 days: {i131_activity:.3f} MBq")

#example 2 - Ir-192
ir192_activity = calculate_activity(370000.0, 73.83, 30)
print(f"Ir-192 activity after 30 days: {ir192_activity:.3f} MBq")

#example 3 - Loop
days = [1, 7, 14, 30]
for day in days:
    act = calculate_activity(100, 8.0252, day)
    print(f"Day {day:2d}: {act:.2f} MBq")

def calculate_dose_at_distance(dose_ref_gy, distance_ref_cm, distance_new_cm):
    """Inverse square low"""
    dose_new_gy = dose_ref_gy * ((distance_ref_cm/distance_new_cm) ** 2)
    return dose_new_gy

new_dose = calculate_dose_at_distance(2.0, 100.0, 120.0)
print(f"the dose at distance 120.0 cm is {new_dose:.3f} Gy")

#because in medical physics we use a standard clinical constant, we can define that constant inside the def.
#def calculate_dose_at_distance(..., distance_ref_cm=100.0):
#however if we want to change it, we can rewrite it

#Exercise 1 - Daily QA Status Function (default tolerance)
def check_output_status(measured_cgy, reference_cgy=100.0, tolerance_pct=2.0):
    deviation_pct = 100 * (measured_cgy - reference_cgy) / reference_cgy
    if abs(deviation_pct) <= tolerance_pct:
       return "pass"
    else:
        return "fail"
    

status_default = check_output_status(101.6)
print(f"For the measured dose of 101.6cGy with reference parameters is {status_default}")
status_strict = check_output_status(101.6, tolerance_pct=1.0)
print(f"For the measured dose of 101.6cGy with tolerance 1.0 is {status_strict}")

#Exercise 2 - Equaivalent Dose in 2 Gy fractions (EQD2 Calculator)
def calculate_eqd2(total_dose_gy, dose_per_fraction_gy, alpha_beta_gy=3.0):
    eqd2 = total_dose_gy * (dose_per_fraction_gy + alpha_beta_gy)/ (2.0 + alpha_beta_gy)
    return eqd2

prostate_hypo = calculate_eqd2(60.0, 3.0)
print(f"EQD2 = {prostate_hypo:.1f} Gy")