file = open("student.txt", "r")
students = file.readlines()
print("students:")
for student in students:
    print(student.strip())
file.close()