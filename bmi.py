import sys

if len(sys.argv) == 3:
    weight = float(sys.argv[1])
    height = float(sys.argv[2])
else:
    print("No weight or height provided. Using default values...")
    weight = 65     # default weight (kg)
    height = 1.70   # default height (m)

bmi = weight / (height * height)

print("BMI:", bmi)