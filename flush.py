file = open("log.txt", "w")

file.write("Student logged in.\n")

file.flush()

print("Data saved immediately.")

file.close()