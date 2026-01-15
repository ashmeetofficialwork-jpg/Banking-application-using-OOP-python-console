# -*- coding: utf-8 -*-
"""

"""

"""
===========================================================
Banking Application Development using OOP in Python
===========================================================

Author: Ashmit Khadka
Module: Object-Oriented Programming
Description:
This console-based application simulates a simple banking
system. It allows users to create accounts, deposit and
withdraw money, check balances, view transaction history,
view account details, list accounts, and close accounts.

OOP Concepts Demonstrated:
- Encapsulation
- Inheritance
- Polymorphism
- Abstraction
===========================================================
"""

from abc import ABC, abstractmethod
from datetime import datetime


# -------------------- ABSTRACT BASE CLASS --------------------
class Account(ABC):
    """
    Abstract base class representing a generic bank account.
    """

    def __init__(self, name, account_number, balance):
        self._name = name
        self._account_number = account_number
        self._balance = balance
        self._transactions = []

        self._add_transaction(
            f"Account created with initial balance £{balance}"
        )

    # -------------------- ENCAPSULATION --------------------
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        self._add_transaction(f"Deposited £{amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount
        self._add_transaction(f"Withdrawn £{amount}")

    def get_balance(self):
        return self._balance

    def get_account_number(self):
        return self._account_number

    def get_account_details(self):
        return {
            "Name": self._name,
            "Account Number": self._account_number,
            "Account Type": self.account_type(),
            "Balance": self._balance
        }

    def print_transactions(self):
        print("\n--- Transaction History ---")
        for t in self._transactions:
            print(t)

    def _add_transaction(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._transactions.append(f"[{timestamp}] {message}")

    # -------------------- ABSTRACTION --------------------
    @abstractmethod
    def account_type(self):
        pass


# -------------------- INHERITANCE --------------------
class SavingsAccount(Account):
    """
    Savings account with interest feature.
    """

    def __init__(self, name, account_number, balance, interest_rate):
        super().__init__(name, account_number, balance)
        self._interest_rate = interest_rate

    def apply_interest(self):
        interest = self._balance * self._interest_rate
        self._balance += interest
        self._add_transaction(
            f"Interest applied at {self._interest_rate * 100}% (£{interest})"
        )

    # -------------------- POLYMORPHISM --------------------
    def account_type(self):
        return "Savings Account"


class CheckingAccount(Account):
    """
    Checking account with transaction fee.
    """

    def __init__(self, name, account_number, balance, fee):
        super().__init__(name, account_number, balance)
        self._fee = fee

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        total = amount + self._fee
        if total > self._balance:
            raise ValueError("Insufficient funds including transaction fee.")

        self._balance -= total
        self._add_transaction(
            f"Withdrawn £{amount} (Fee £{self._fee})"
        )

    def account_type(self):
        return "Checking Account"


# -------------------- BANK CLASS --------------------
class Bank:
    """
    Bank class responsible for managing multiple accounts.
    """

    def __init__(self):
        self._accounts = {}

    def create_account(self, account):
        acc_num = account.get_account_number()
        if acc_num in self._accounts:
            raise ValueError("Account number already exists.")
        self._accounts[acc_num] = account

    def get_account(self, account_number):
        return self._accounts.get(account_number)

    def list_accounts(self):
        if not self._accounts:
            print("No accounts available.")
            return
        for acc in self._accounts.values():
            print(f"{acc.get_account_number()} - {acc.account_type()}")

    def close_account(self, account_number):
        if account_number not in self._accounts:
            raise ValueError("Account not found.")
        del self._accounts[account_number]


# -------------------- USER INTERFACE --------------------
def main():
    bank = Bank()

    while True:
        print("\n====== BANKING SYSTEM MENU ======")
        print("1. Create Savings Account")
        print("2. Create Checking Account")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Balance")
        print("6. View Transaction History")
        print("7. Apply Interest (Savings Account)")
        print("8. Exit")
        print("9. View Account Details")
        print("10. List All Accounts")
        print("11. Close Account")

        choice = input("Select an option: ")

        try:
            if choice == "1":
                name = input("Enter name: ")
                acc_num = input("Enter account number: ")
                balance = float(input("Enter initial balance: "))
                rate = float(input("Enter interest rate (e.g. 0.05): "))

                account = SavingsAccount(name, acc_num, balance, rate)
                bank.create_account(account)
                print("Savings account created successfully.")

            elif choice == "2":
                name = input("Enter name: ")
                acc_num = input("Enter account number: ")
                balance = float(input("Enter initial balance: "))
                fee = float(input("Enter transaction fee: "))

                account = CheckingAccount(name, acc_num, balance, fee)
                bank.create_account(account)
                print("Checking account created successfully.")

            elif choice == "3":
                acc = bank.get_account(input("Enter account number: "))
                acc.deposit(float(input("Enter deposit amount: ")))
                print("Deposit successful.")

            elif choice == "4":
                acc = bank.get_account(input("Enter account number: "))
                acc.withdraw(float(input("Enter withdrawal amount: ")))
                print("Withdrawal successful.")

            elif choice == "5":
                acc = bank.get_account(input("Enter account number: "))
                print(f"Current balance: £{acc.get_balance()}")

            elif choice == "6":
                acc = bank.get_account(input("Enter account number: "))
                acc.print_transactions()

            elif choice == "7":
                acc = bank.get_account(input("Enter account number: "))
                if isinstance(acc, SavingsAccount):
                    acc.apply_interest()
                    print("Interest applied successfully.")
                else:
                    print("Interest only applies to Savings Accounts.")

            elif choice == "9":
                acc = bank.get_account(input("Enter account number: "))
                details = acc.get_account_details()
                print("\n--- Account Details ---")
                for k, v in details.items():
                    print(f"{k}: {v}")

            elif choice == "10":
                print("\n--- All Bank Accounts ---")
                bank.list_accounts()

            elif choice == "11":
                acc_num = input("Enter account number to close: ")
                bank.close_account(acc_num)
                print("Account closed successfully.")

            elif choice == "8":
                print("Thank you for using the Banking System.")
                break

            else:
                print("Invalid menu option.")

        except AttributeError:
            print("Account not found.")
        except ValueError as e:
            print(f"Error: {e}")


# -------------------- PROGRAM ENTRY POINT --------------------
if __name__ == "__main__":
    main()
"""
===========================================================
Banking Application Development using OOP in Python
===========================================================

Author: ASHMIT KHADKA
Module: Object-Oriented Programming
Description:
This console-based application simulates a simple banking
system. It allows users to create accounts, deposit and
withdraw money, check balances, view transaction history,
view account details, list accounts, and close accounts.

OOP Concepts Demonstrated:
- Encapsulation
- Inheritance
- Polymorphism
- Abstraction
===========================================================
"""

from abc import ABC, abstractmethod
from datetime import datetime


# -------------------- ABSTRACT BASE CLASS --------------------
class Account(ABC):
    """
    Abstract base class representing a generic bank account.
    """

    def __init__(self, name, account_number, balance):
        self._name = name
        self._account_number = account_number
        self._balance = balance
        self._transactions = []

        self._add_transaction(
            f"Account created with initial balance £{balance}"
        )

    # -------------------- ENCAPSULATION --------------------
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        self._add_transaction(f"Deposited £{amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount
        self._add_transaction(f"Withdrawn £{amount}")

    def get_balance(self):
        return self._balance

    def get_account_number(self):
        return self._account_number

    def get_account_details(self):
        return {
            "Name": self._name,
            "Account Number": self._account_number,
            "Account Type": self.account_type(),
            "Balance": self._balance
        }

    def print_transactions(self):
        print("\n--- Transaction History ---")
        for t in self._transactions:
            print(t)

    def _add_transaction(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._transactions.append(f"[{timestamp}] {message}")

    # -------------------- ABSTRACTION --------------------
    @abstractmethod
    def account_type(self):
        pass


# -------------------- INHERITANCE --------------------
class SavingsAccount(Account):
    """
    Savings account with interest feature.
    """

    def __init__(self, name, account_number, balance, interest_rate):
        super().__init__(name, account_number, balance)
        self._interest_rate = interest_rate

    def apply_interest(self):
        interest = self._balance * self._interest_rate
        self._balance += interest
        self._add_transaction(
            f"Interest applied at {self._interest_rate * 100}% (£{interest})"
        )

    # -------------------- POLYMORPHISM --------------------
    def account_type(self):
        return "Savings Account"


class CheckingAccount(Account):
    """
    Checking account with transaction fee.
    """

    def __init__(self, name, account_number, balance, fee):
        super().__init__(name, account_number, balance)
        self._fee = fee

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        total = amount + self._fee
        if total > self._balance:
            raise ValueError("Insufficient funds including transaction fee.")

        self._balance -= total
        self._add_transaction(
            f"Withdrawn £{amount} (Fee £{self._fee})"
        )

    def account_type(self):
        return "Checking Account"


# -------------------- BANK CLASS --------------------
class Bank:
    """
    Bank class responsible for managing multiple accounts.
    """

    def __init__(self):
        self._accounts = {}

    def create_account(self, account):
        acc_num = account.get_account_number()
        if acc_num in self._accounts:
            raise ValueError("Account number already exists.")
        self._accounts[acc_num] = account

    def get_account(self, account_number):
        return self._accounts.get(account_number)

    def list_accounts(self):
        if not self._accounts:
            print("No accounts available.")
            return
        for acc in self._accounts.values():
            print(f"{acc.get_account_number()} - {acc.account_type()}")

    def close_account(self, account_number):
        if account_number not in self._accounts:
            raise ValueError("Account not found.")
        del self._accounts[account_number]


# -------------------- USER INTERFACE --------------------
def main():
    bank = Bank()

    while True:
        print("\n====== BANKING SYSTEM MENU ======")
        print("1. Create Savings Account")
        print("2. Create Checking Account")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Balance")
        print("6. View Transaction History")
        print("7. Apply Interest (Savings Account)")
        print("8. Exit")
        print("9. View Account Details")
        print("10. List All Accounts")
        print("11. Close Account")

        choice = input("Select an option: ")

        try:
            if choice == "1":
                name = input("Enter name: ")
                acc_num = input("Enter account number: ")
                balance = float(input("Enter initial balance: "))
                rate = float(input("Enter interest rate (e.g. 0.05): "))

                account = SavingsAccount(name, acc_num, balance, rate)
                bank.create_account(account)
                print("Savings account created successfully.")

            elif choice == "2":
                name = input("Enter name: ")
                acc_num = input("Enter account number: ")
                balance = float(input("Enter initial balance: "))
                fee = float(input("Enter transaction fee: "))

                account = CheckingAccount(name, acc_num, balance, fee)
                bank.create_account(account)
                print("Checking account created successfully.")

            elif choice == "3":
                acc = bank.get_account(input("Enter account number: "))
                acc.deposit(float(input("Enter deposit amount: ")))
                print("Deposit successful.")

            elif choice == "4":
                acc = bank.get_account(input("Enter account number: "))
                acc.withdraw(float(input("Enter withdrawal amount: ")))
                print("Withdrawal successful.")

            elif choice == "5":
                acc = bank.get_account(input("Enter account number: "))
                print(f"Current balance: £{acc.get_balance()}")

            elif choice == "6":
                acc = bank.get_account(input("Enter account number: "))
                acc.print_transactions()

            elif choice == "7":
                acc = bank.get_account(input("Enter account number: "))
                if isinstance(acc, SavingsAccount):
                    acc.apply_interest()
                    print("Interest applied successfully.")
                else:
                    print("Interest only applies to Savings Accounts.")

            elif choice == "9":
                acc = bank.get_account(input("Enter account number: "))
                details = acc.get_account_details()
                print("\n--- Account Details ---")
                for k, v in details.items():
                    print(f"{k}: {v}")

            elif choice == "10":
                print("\n--- All Bank Accounts ---")
                bank.list_accounts()

            elif choice == "11":
                acc_num = input("Enter account number to close: ")
                bank.close_account(acc_num)
                print("Account closed successfully.")

            elif choice == "8":
                print("Thank you for using the Banking System.")
                break

            else:
                print("Invalid menu option.")

        except AttributeError:
            print("Account not found.")
        except ValueError as e:
            print(f"Error: {e}")


# -------------------- PROGRAM ENTRY POINT --------------------
if __name__ == "__main__":
    main()