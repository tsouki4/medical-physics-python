import math 
#Lists & Loops (for and while)

#Lists ([...])
gantry_angles = [0, 51, 102, 153, 204, 255, 306]
daily_outputs_cgy = [100.2, 99.8, 101.5, 102.3, 98.9]
len(gantry_angles) #check how many items are in a list
gantry_angles.append(357) #add a new item to the end
print(gantry_angles)
print(f"in the list are: {len(gantry_angles)}")

# The for Loop -> repeat once per item
for angle in gantry_angles:
    print(f"rotating gantry to {angle} degrees ...")

#The while Loop -> repeat until a condition changes
#A while loop keeps running as long as a condition remains true 
#(useful for simulating decay or cumulative dose until a threshold is reached)
delivered_dose = 0.0
target_dose = 10.0
while delivered_dose < target_dose:
    delivered_dose += 2.0 #Shorthand for: delivered_dose = delivered_dose + 2.0
    print(f"delivered so far: {delivered_dose:.1f} Gy")

#EXAMPLE
# Combining lists, for loops, and conditionals (Week 1 Capstone preview!)
daily_deviations_pct = [0.4, -0.8, 1.9, 2.4, -0.3, 3.1, 1.1]
out_of_tolerance_count = 0

for day, dev in enumerate(daily_deviations_pct, start=1): #enumerate is a build in tool that takes a list that handls 2 things. So thats why for uses two variables (day, dev)
    if abs(dev) > 2.0:
        print(f"Day {day}: {dev:+.1f}% -> OUT OF TOLERANCE")
        out_of_tolerance_count += 1
    else:
        print(f"Day {day}: {dev:+.1f}% -> OK")

print(f"\nTotal days exceeding ±2.0%: {out_of_tolerance_count}")

#range is a build in number generatior for repeating a for loop a specific number of times.
#range(start, stop) -> general starts from 0 but we say start from 1. also it stops one before.
#so if we have a list [1, 2, 3, 4, 5] the range(1,5) gives 1,2,3,4.
#so we use range(1,5+1) which gives 1,2,3,4,5

#Exercise 1:
# Cumulative fraction dose (for loop + range)
dose_per_fraction_gy = 2.0
total_fractions = 5
cumulative_dose = 0.0
for fraction in range(1, total_fractions + 1): 
    cumulative_dose += dose_per_fraction_gy 
    print(f"Fraction {fraction} cumulative dose: {cumulative_dose:.1f} Gy")

#Exercise 2: 
# beam energy filter (for loop + if)
beam_energies_mv = [6, 10, 6, 15, 18, 6, 10]
high_energy_count = 0
for energy in beam_energies_mv:
    if energy >=15:
        high_energy_count += 1

print(f"Number of high energy beams (>=15MV): {high_energy_count}")

#Exercise 3:
# Isotope decay until safe storage level (while loop)
activity_mbq = 100
half_life_d = 8.02 #I-131
days = 0
while activity_mbq >= 1.0:
    days += 1
    activity_mbq = 100.0 * math.exp(-math.log(2)*days/half_life_d)

print(f"It needs {days} to reach activity < 1MBq (final: {activity_mbq: .2f} MBq)")

#Exercise 4:
#Lead shielding attenuation (while loop)
current_rate_usv_h = 800.0
hvl_count = 0
while current_rate_usv_h >= 2.5:
    hvl_count += 1
    current_rate_usv_h *=  0.5
print(f"The room needs {hvl_count} HVL of lead to reduce the exposure rate to {current_rate_usv_h:.3f} uSv/h")
