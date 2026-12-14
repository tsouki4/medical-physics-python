import math
print("Medical physics environment ready")
#exercise 1: monitor units
prescribed_dose_cgy = 200.0
output_factor = 1.024
monitor_units = prescribed_dose_cgy / output_factor
print(f"requred monitor units: {monitor_units: .1f} MU")
#exercise 2: inverse square low
d1 = 100.0
d2 = 110.0
intensity_ratio = (d1/d2) ** 2
print(f"intensity ratio at {d2} cm: {intensity_ratio:.3f}")
#exercise 3: decay
initial_activity_mbq = 0.67
half_time_d = 8.0252
time_d = 3
activity = initial_activity_mbq * math.exp(-math.log(2)*time_d/half_time_d)
print(f"the activity of I-131 with initial activity {initial_activity_mbq} MBq after {time_d} days is {activity: .3f} MBq")