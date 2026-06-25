name = input("Enter Candidate Name: ")
age = int(input("Enter Age: "))
score = int(input("Enter Score: "))
number = int(input("Enter Lucky Number: "))

print("\n" + "=" * 40)
print("      SMART CANDIDATE ANALYZER")
print("=" * 40)

# Eligibility Check
eligible = age >= 18 and score >= 70

# Performance Rating
if score >= 90:
    rating = "Excellent"
elif score >= 75:
    rating = "Good"
elif score >= 60:
    rating = "Average"
else:
    rating = "Poor"

# Number Analysis
parity = "Even" if number % 2 == 0 else "Odd"

if number > 0:
    sign = "Positive"
elif number < 0:
    sign = "Negative"
else:
    sign = "Zero"

square = number ** 2
cube = number ** 3

div2 = number % 2 == 0
div3 = number % 3 == 0
div5 = number % 5 == 0

binary = bin(number)

left_shift = number << 1
right_shift = number >> 1
bitwise_not = ~number

# Score Statistics
double_score = score * 2
score_square = score ** 2

# Final Report
print(f"Name          : {name}")
print(f"Age           : {age}")
print(f"Score         : {score}")

print("\nCandidate Status")
print("-" * 20)
print(f"Eligibility   : {'Eligible' if eligible else 'Not Eligible'}")
print(f"Performance   : {rating}")

print("\nLucky Number Analysis")
print("-" * 20)
print(f"Number        : {number}")
print(f"Type          : {parity}")
print(f"Sign          : {sign}")
print(f"Square        : {square}")
print(f"Cube          : {cube}")

print("\nDivisibility")
print("-" * 20)
print(f"Divisible by 2: {div2}")
print(f"Divisible by 3: {div3}")
print(f"Divisible by 5: {div5}")

print("\nBitwise Analysis")
print("-" * 20)
print(f"Binary        : {binary}")
print(f"Left Shift    : {left_shift}")
print(f"Right Shift   : {right_shift}")
print(f"Bitwise NOT   : {bitwise_not}")

print("\nScore Analysis")
print("-" * 20)
print(f"Double Score  : {double_score}")
print(f"Score Square  : {score_square}")

print("=" * 40)