# Student Record Management System

# Writing student records
file = open("students.txt", "w")

file.write("Ali, BSCS\n")
file.write("Ahmed, BBA\n")
file.write("Sara, BSIT\n")

file.close()

# Reading the entire file
file = open("students.txt", "r")

print("----- All Student Records -----")
print(file.read())

# Move pointer to beginning
file.seek(0)

print("\nCurrent File Position:", file.tell())

# Read first line
print("\nFirst Student Record:")
print(file.readline())

# Current position after reading one line
print("Current Position:", file.tell())

# Read remaining lines
print("\nRemaining Student Records:")
remaining = file.readlines()

for student in remaining:
    print(student.strip())

file.close()

print("\nFile closed successfully.")