students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students.append((name, marks))

total = 0

for student in students:
    total += student[1]

average = total / n

topper = students[0]

for student in students:
    if student[1] > topper[1]:
        topper = student

print("Student Details:", students)
print("Average Marks:", average)
print("Topper:", topper[0])
print("Highest Marks:", topper[1])
