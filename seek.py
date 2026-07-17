file = open("student.txt", "r")

print(file.read(10))

file.seek(0)

print("Reading again:")
print(file.read())

file.close()