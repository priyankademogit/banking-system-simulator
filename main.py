from bank import Bank

bank = Bank()

while True:

    print("\n")
    print("=" * 40)
    print("      BANKING SYSTEM MENU")
    print("=" * 40)
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Display Account")
    print("6. View Transactions")
    print("7. Exit")

    try:
        choice = int(input("Enter Choice: "))

        if choice == 1:

            acc_no = input("Enter Account Number: ")
            name = input("Enter Name: ")
            balance = float(input("Enter Initial Deposit: "))

            bank.create_account(
                acc_no,
                name,
                balance
            )

        elif choice == 2:

            acc_no = input("Enter Account Number: ")
            amount = float(input("Enter Deposit Amount: "))

            bank.deposit(acc_no, amount)

        elif choice == 3:

            acc_no = input("Enter Account Number: ")
            amount = float(input("Enter Withdrawal Amount: "))

            bank.withdraw(acc_no, amount)

        elif choice == 4:

            acc_no = input("Enter Account Number: ")

            bank.check_balance(acc_no)

        elif choice == 5:

            acc_no = input("Enter Account Number: ")

            bank.display_account(acc_no)

        elif choice == 6:

            acc_no = input("Enter Account Number: ")

            bank.view_transactions(acc_no)

        elif choice == 7:

            print("Thank You For Using Banking System!")
            break

        else:
            print("Invalid Choice!")

    except ValueError:
        print("Please Enter Valid Input!")