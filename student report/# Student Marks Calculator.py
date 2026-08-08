# Student Marks Calculator

# String
student_name = input("Enter student name: ")

# List - storing marks of 5 subjects
marks = []

for i in range(1, 6):
    mark = int(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

# Tuple - storing subject names
subjects = ("Python", "Java", "DBMS", "Computer Networks", "Maths")

# Dictionary - storing subject and marks
subject_marks = dict(zip(subjects, marks))

# Calculate total and percentage
total = sum(marks)
percentage = total / 5

# Set - storing possible grades
grades = {"A", "B", "C", "D", "F"}

# Calculate grade
if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
else:
    grade = "F"

# Display result
print("\n========== STUDENT RESULT ==========")
print("Student Name:", student_name)

print("\nSubject Marks:")
for subject, mark in subject_marks.items():
    print(subject, ":", mark)

print("\nTotal Marks:", total, "/ 500")
print("Percentage:", percentage, "%")
print("Grade:", grade)

print("\nAvailable Grades:", grades)