file = open("data.txt", "w")

lines = ["Apple\n", "Banana\n", "Orange\n"]

file.writelines(lines)

file.close()