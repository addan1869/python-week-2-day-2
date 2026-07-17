try:
    marks = int(input("Enter your marks: "))

    percentage = (marks / 500) * 100

    print("Percentage =", percentage, "%")

except:
    print("Please enter valid numeric marks.")