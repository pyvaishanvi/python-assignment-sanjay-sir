balance = 1000

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Balance:", balance)

    elif choice == 2:
        amt = int(input("Enter deposit amount: "))
        if amt > 0:
            balance += amt
            print("Deposited successfully")
        else:
            print("Invalid amount")

    elif choice == 3:
        amt = int(input("Enter withdraw amount: "))
        if amt > balance:
            print("Insufficient balance")
        elif amt <= 0:
            print("Invalid amount")
        else:
            balance -= amt
            print("Withdraw successful")

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")