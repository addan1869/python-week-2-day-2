try:
    password = int(input("Enter 4-digit PIN: "))

    if password == 1234:
        print("Login Successful")
    else:
        print("Incorrect PIN")

except ValueError:
    print("PIN should contain numbers only.")