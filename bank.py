import json
import os
from account import Account


class Bank:
    def __init__(self):
        self.accounts = {}
        self.file_name = "accounts.json"
        self.load_accounts()

    def create_account(self, acc_no, name, balance):
        if acc_no in self.accounts:
            print("Account already exists!")
            return

        account = Account(acc_no, name, balance)
        account.transactions.append(f"Initial Deposit ₹{balance}")

        self.accounts[acc_no] = account
        self.save_accounts()

        print("Account created successfully!")

    def deposit(self, acc_no, amount):
        if acc_no not in self.accounts:
            print("Account not found!")
            return

        if self.accounts[acc_no].deposit(amount):
            self.save_accounts()
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def withdraw(self, acc_no, amount):
        if acc_no not in self.accounts:
            print("Account not found!")
            return

        if self.accounts[acc_no].withdraw(amount):
            self.save_accounts()
            print("Withdrawal successful!")
        else:
            print("Insufficient balance!")

    def check_balance(self, acc_no):
        if acc_no in self.accounts:
            print(
                f"Current Balance: ₹{self.accounts[acc_no].balance}"
            )
        else:
            print("Account not found!")

    def display_account(self, acc_no):
        if acc_no not in self.accounts:
            print("Account not found!")
            return

        details = self.accounts[acc_no].get_details()

        print("\n----- ACCOUNT DETAILS -----")
        for key, value in details.items():
            print(f"{key}: {value}")

    def view_transactions(self, acc_no):
        if acc_no not in self.accounts:
            print("Account not found!")
            return

        print("\n----- TRANSACTION HISTORY -----")

        if not self.accounts[acc_no].transactions:
            print("No transactions available.")
        else:
            for transaction in self.accounts[acc_no].transactions:
                print(transaction)

    def save_accounts(self):
        data = {}

        for acc_no, account in self.accounts.items():
            data[acc_no] = {
                "name": account.name,
                "balance": account.balance,
                "transactions": account.transactions
            }

        with open(self.file_name, "w") as file:
            json.dump(data, file, indent=4)

    def load_accounts(self):
        if not os.path.exists(self.file_name):
            return

        try:
            with open(self.file_name, "r") as file:
                data = json.load(file)

            for acc_no, details in data.items():
                account = Account(
                    acc_no,
                    details["name"],
                    details["balance"]
                )

                account.transactions = details["transactions"]

                self.accounts[acc_no] = account

        except:
            pass