
# Student Grade Calculator

name = input("Enter student name: ")

marks = float(input("Enter obtained marks: "))
total_marks = 100

percentage = (marks / total_marks) * 100

if percentage >= 80:
    grade = "A+"
elif percentage >= 70:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 50:
    grade = "C"
else:
    grade = "Fail"

print("\n----- Student Result -----")
print("Name:", name)
print("Obtained Marks:", marks)
print("Percentage:", percentage, "%")
print("Grade:", grade)
