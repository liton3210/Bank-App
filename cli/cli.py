"""
cli.py

The terminal interface. This is the ONLY file that uses input()/print().
It calls into account_service for all the actual logic.
"""

from exceptions import AppError
from services.account_service import create_account, login_account, deposit, withdraw, transfer


def run():
    while True:
        print("\n" + "Islami Bank".center(40))
        print("=" * 40)
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            handle_create_account()
        elif choice == "2":
            handle_login()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")


def handle_create_account():
    try:
        name = input("Name: ").strip()
        nid = input("NID: ").strip()
        pin = input("Create 4-digit PIN: ").strip()

        account = create_account(name, nid, pin)

        print("\nAccount created successfully!")
        print(f"Account Number: {account.account_number}")
    except AppError as e:
        print(f"\nError: {e}")


def handle_login():
    try:
        account_number = int(input("Account Number: ").strip())
        pin = input("PIN: ").strip()

        account = login_account(account_number, pin)
        print(f"\nWelcome, {account.name}!")
        account_menu(account)
    except AppError as e:
        print(f"\nError: {e}")
    except ValueError:
        print("\nAccount number must be digits only.")


def account_menu(account):
    while True:
        print(f"\nBalance: {account.balance} TK")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Logout")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                amount = int(input("Amount: ").strip())
                account = deposit(account.account_number, amount)
                print(f"Deposited. New balance: {account.balance}")
            elif choice == "2":
                amount = int(input("Amount: ").strip())
                account = withdraw(account.account_number, amount)
                print(f"Withdrawn. New balance: {account.balance}")
            elif choice == "3":
                break
            else:
                print("Invalid option, try again.")
        except AppError as e:
            print(f"\nError: {e}")
        except ValueError:
            print("\nAmount must be digits only.")