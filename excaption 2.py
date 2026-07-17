#. Bank Withdrawal System

balance = 10000

try:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= balance:
        balance = balance - amount
        print("Withdrawal Successful")
        print("Remaining Balance:", balance)
    else:
        print("Insufficient Balance")

except ValueError:
    print("Please enter numbers only.")