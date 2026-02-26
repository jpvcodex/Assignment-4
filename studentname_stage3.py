name = input("Enter student name: ")
m1 = float(input("Subject 1 marks: "))
m2 = float(input("Subject 2 marks: "))
m3 = float(input("Subject 3 marks: "))

total = m1 + m2 + m3
percentage = (total / 300) * 100

# Grade Logic
if percentage >= 75:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 40:
    grade = "C"
else:
    grade = "F"

print(f"\n{name}")
print(f"Total: {total}/300")
print(f"Percentage: {round(percentage, 2)}%")
print(f"Grade: {grade}")
