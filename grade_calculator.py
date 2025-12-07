# Project: Student Grade Calculator
# Author: <Your Name>
# Description:
#   A simple Python program that takes marks for 5 subjects,
#   calculates total, percentage, and assigns a grade.
print("=== Student Grade Calculator ===")

# 1. Take input marks
m1 = float(input("Enter marks for Subject 1: "))
m2 = float(input("Enter marks for Subject 2: "))
m3 = float(input("Enter marks for Subject 3: "))
m4 = float(input("Enter marks for Subject 4: "))
m5 = float(input("Enter marks for Subject 5: "))

# 2. Calculate total and percentage
total = m1 + m2 + m3 + m4 + m5
percentage = (total / 500) * 100   # 5 subjects, each out of 100

# 3. Decide grade
if percentage >= 85:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 65:
    grade = "C"
elif percentage >= 55:
    grade = "D"
else:
    grade = "F"

# 4. Print result
print("\n--- Result ---")
print("Total Marks:", total)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
