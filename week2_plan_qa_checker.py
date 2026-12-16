#Multi-Beam plan & OAR QA checker
# 4 beam pelvic radiotherapy plan (25 fractions) by:
# 1. Computing each beam's delivered dose per fraction from its Monitor Units (MU), output factor, and percentage depth dose (PDD).
# 2. Summing total target dose across all fractions and checking if it falls within  2.0% of the prescription (50.0 Gy).
# 3. Checking Organ-at-Risk (OAR) maximum doses against clinical tolerance limits.
# 4. Printing a structured clinical plan QA report.

# Machine calibration: cGy per MU at reference depth for each photon energy
machine_output_cgy_per_mu = {
    "6MV": 1.002,
    "10MV": 0.998,
    "15MV": 1.005,
}

# Treatment beams: each beam stores its energy, planned MU, and PDD (as a fraction, e.g., 0.785 = 78.5%)
plan_beams = {
    "Beam_1_AP": {"energy": "10MV", "mu": 68.0, "pdd": 0.790},
    "Beam_2_PA": {"energy": "10MV", "mu": 72.0, "pdd": 0.765},
    "Beam_3_LLAT": {"energy": "15MV", "mu": 64.0, "pdd": 0.715},
    "Beam_4_RLAT": {"energy": "15MV", "mu": 65.0, "pdd": 0.710},
}

# Plan prescription parameters
num_fractions = 25
prescribed_total_gy = 50.0

# OAR tolerances and planned max doses (in Gy)
oar_limits_gy = {
    "Bowel Bag": 45.0,
    "Bladder": 50.0,
    "Rectum": 50.0,
    "Femoral Heads": 45.0,
}

planned_oar_doses_gy = {
    "Bowel Bag": 43.2,
    "Bladder": 51.4,
    "Rectum": 48.9,
    "Femoral Heads": 38.5,
}

def calculate_beam_dose_gy(mu, energy, pdd, output_db):
    if energy not in output_db:
        return None
    cal_factor = output_db[energy]
    dose_gy = (mu * cal_factor * pdd) / 100.0
    return dose_gy

def evaluate_target_dose(delivered_gy, prescribed_gy, tolerance_pct=2.0):
    dev = 100 * (delivered_gy - prescribed_gy) / prescribed_gy
    if abs(dev) <= tolerance_pct:
        return "PASS"
    else:
        return "FAIL"

def evaluate_oar_status(planned_gy, limit_gy):
    if planned_gy <= limit_gy:
        return "PASS"
    else:
        return "EXCEEDED"
# beam by beam dose summary
print("---Beam by beam dose summary---")
fraction_dose_gy = 0.0
for beam_name, beam_data in plan_beams.items():
    energy = beam_data["energy"]
    mu = beam_data["mu"]
    pdd = beam_data["pdd"]

    beam_dose_gy = calculate_beam_dose_gy(beam_data["mu"], beam_data["energy"], beam_data["pdd"], machine_output_cgy_per_mu)
    fraction_dose_gy += beam_dose_gy
    print(f"{beam_name} ({energy}, {mu:.1f} MU): {beam_dose_gy:.3f} Gy")
# target prescription check
print("\n--- Target Prescription Check ---")
total_delivered_gy = fraction_dose_gy * num_fractions
target_dose = evaluate_target_dose(total_delivered_gy, prescribed_total_gy)
print(
    f"Fraction dose: {fraction_dose_gy:.3f} Gy | "
    f"Total delivered: {total_delivered_gy:.2f} Gy vs. "
    f"Prescribed: {prescribed_total_gy:.1f} Gy --> {target_dose}"
)
# OAR constraint check
print("\n--- OAR Constraint Check ---")
for organ, planned_dose in oar_limits_gy.items():
    limits_gy = oar_limits_gy[organ]
    planned_gy = planned_oar_doses_gy[organ]

    oar_status = evaluate_oar_status(planned_gy,limits_gy)
    print(f"{organ}: Planned {planned_gy:.2f} Gy, Limit {limits_gy:.2f} Gy --> {oar_status}")

