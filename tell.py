file = open("data.txt", "r")

print(file.tell())

file.read(5)

print(file.tell())

file.close()