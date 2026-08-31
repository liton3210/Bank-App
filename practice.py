import datetime
import random
import json
import os

def main():
    islami_bank = []
    load_data(islami_bank)
    while True:
        
        customer = menu()
        if customer == 'l':
            load_data(islami_bank)

        elif customer == 'c':
            create_account(islami_bank)

        elif customer == 's':
            save_account(islami_bank)

        elif customer == 'o':
            login(islami_bank)

        elif customer == 'q':
            closed()
            break
 
        
def menu():
    print("\nl = Load data")
    print("c = Create acount")
    print("s = Save")
    print("o = Login")
    print("q = Exit")

    
    customer = input("Choose an option: ").strip().lower()
    return customer
    

def load_data(islami_bank):

    if not os.path.exists("bank.json"):
        with open("bank.json", "w", encoding='utf-8') as file:
            json.dump([], file, indent=4, ensure_ascii=False)
        return 
    if os.path.getsize("bank.json") == 0:
        with open("bank.json", "w", encoding='utf-8') as file:
            json.dump([], file, indent=4, ensure_ascii=False)

    with open("bank.json", "r", encoding='utf-8') as file:
        data = json.load(file)

    islami_bank.clear()
    islami_bank.extend(data)


def create_account(islami_bank):
    name = input("Name: ".title()).strip().lower()

    while True:
        print("\nEnter 10 digits nid")
        nid = input("NID: ").strip()

        if not nid.isdigit():
            print("NID must contain only numbers!")
        elif len(nid) > 10:
            print("More than 10 digits nid not allowd!")
        elif len(nid) < 10:
            print("Less than 10 digits nid not allowed!")
        else:
            
            break

    while True:
        pin = input("Create 4 digits pin: ").strip()
        if not pin.isdigit():
            print("invalid! PIN must contain only numbers")
        
        elif len(pin) > 4:
            print("Too high! PIN must be 4 digits")
        elif len(pin) < 4:
            print("Too low! PIN must be 4 digits")
            
        else:
            
            break

    while True:
        account_number = random.randint(100000000, 999999999)
        exists = False
        for user in islami_bank:
            if user["account_number"] == account_number:
                exists = True
                break
        if not exists:
            break

    user = {
        "name": name,
        "nid":  nid,
        "account_number": account_number,
        "pin": pin,
        "balance": 0,
        "status": "Active",
        "account_type": "Savings",
        "created_date": datetime.datetime.now().strftime("%d-%m-%Y"),
        "user_statement": []
        }

    islami_bank.append(user)

    print("\n~~~~~~~~~~Account created successfully~~~~~~~~~~")
    print(f"Name:           {name.title()}")
    print(f"NID:            {nid}")
    print(f"Account Number: {account_number}")
    print(f"Pin:             {pin}")
    print(f"Balance:        {user['balance']} TK")  


def save_account(islami_bank):

    with open("bank.json", "w", encoding='utf-8') as file:
        json.dump(islami_bank, file, indent=4, ensure_ascii=False)


def login(islami_bank):
    try:
        account_number = int(input("Account Number: "))
    except ValueError:
        print("Enter digits")
        return

    user_found = None

    for user in islami_bank:
        if account_number == user['account_number']:
            user_found = user
            break
    if user_found is None:
        print("Invalid account number!")
        return

    attempt = 3
    while attempt > 0:
        
        pin = input("PIN: ").strip()

        if pin == user_found['pin']:
            print("Login successfully!")
            account_menu(user_found, islami_bank)
            return
        attempt -= 1
        if attempt>0:
            print(f"Wrong PIN! {attempt} attempt's remaining.")
    print("Your account has been temporarily blocked.")
    print("Please call 1642 to unlocked.")


def account_menu(user, islami_bank):
    while True:
        print("\n~~~~~~~~~ Account Menu ~~~~~~~~~~")
        print("1. Balance")
        print("2. Deposit")
        print("3. withdraw")
        print("4. Transfer")
        print("5. Interest")
        print("6. setting_option")
        print("7. Logout")

        choice = input("Choose an option: ").strip().lower()

        if choice == '1':
            check_balance(user)

        elif choice == '2':
            deposit_amount(user, islami_bank)
            

        elif choice == '3':
            withdraw_amount(user, islami_bank)
            

        elif choice == '4':
            transfer_money(user, islami_bank)

        elif choice == '5':
            interest(user)  
        elif choice == '6':
            setting_option(user, islami_bank) 

        elif choice == '7':
            account_logout()
            print("Logout successfully!")
            break


def date_time():

    date = datetime.datetime.now()
    print(f"\nDate {date.strftime('%d-%m-%Y')}")


def check_balance(user):

    print(f"\nBalance: {user['balance']} TK")


def deposit_amount(user, islami_bank):

    try:
        amount = int(input("Amount: "))
    except ValueError:
        print("Invalid Value")
        return

    date_time()

    user['balance'] += amount

    user['user_statement'].append(f"{datetime.datetime.now().strftime
        ('%d-%m-%Y')} | Deposit | +৳ {amount:,}") 

    print(f"\n৳ {amount:,} has been deposited to {user['account_number']}")
    print(f"Total Balance ৳ {user['balance']} ")
    
      

    save_account(islami_bank)


def withdraw_amount(user, islami_bank):

    try:
        amount = int(input("Amount: "))
    except ValueError:
        print("Invalid Value")
        return

    if amount > user['balance']:
        print("\nInsufficient Balance!\n")
        return

    user['balance'] -= amount

    user['user_statement'].append(f"{datetime.datetime.now().strftime
        ('%d-%m-%Y')} | withdrawn | -৳ {amount:,}") 

    date_time()

    print(f"\nWithdrawn ৳ {amount:,} ")
    print(f"\nCurrent Balance ৳ {user['balance']:,}\n")
    
    save_account(islami_bank)


def transfer_money(user, islami_bank):
    transfer_number = int(input("\nReceive Number: "))

    # Find receiver account
    receiver = None
    for person in islami_bank:
        if person['account_number'] == transfer_number:
            receiver = person
            break

    # If no receiver
    if receiver is None:
        print("\nInvalid account number!\n")
        return
    
    # Money can't transfer by own account
    if receiver['account_number'] == user['account_number']:
        print("\nYou can't transfer money to your own account!\n")
        return

    try:
        amount = int(input("Amount: "))
    except ValueError:
        print("Invalid")

    # Balance check
    if amount > user['balance']:
        print("\nInsufficient Balance!\n")
        return

    
    # Transferred
    user['balance'] -= amount

    user['user_statement'].append(f"{datetime.datetime.now().strftime
        ('%d-%m-%Y')} | Transferred | -৳ {amount:,}") 

    receiver['balance'] += amount

    user['user_statement'].append(f"{datetime.datetime.now().strftime
        ('%d-%m-%Y')} | Receive | +৳ {amount:,}") 

    date_time()

    print(f"\nTransfered ৳ {amount} ") 

    save_account(islami_bank)


def interest(user):

    print("\nPer thousand 2 percent intereset")
    interest_rate = 2

    get_interest = (user['balance'] * interest_rate ) // 100
    user['balance'] += get_interest

    print(f"\nYour total interest ৳ {get_interest:,}")
    print(f"\nYour current balance is ৳ {user['balance']:,}")


def account_logout(): 
    pass


def setting_option(user, islami_bank):

    while True:

        print("\n===========Setting============\n")
        print("1. Change PIN")
        print("2. Change Name")
        print("3. Change NID")
        print("4. Account details")
        print("5. Statement")
        print("6. Back")

        choice = input("Enter a choice: ")
        if choice == '1':
            change_pin(user, islami_bank)
        elif choice == '2':
            change_name(user, islami_bank)

        elif choice == '3':
            change_nid(user, islami_bank)

        elif choice == '4':
            check_account_details(user)

        elif choice == '5':
            bank_statement(user)
        
        elif choice == '6':
            home_menu()
            break


def change_pin(user, islami_bank):

    while True:

        current_pin = input("Enter Current PIN: ").strip()

        if current_pin != user['pin']:
            print("Invalid PIN")
            continue

        new_pin = input("Enter New PIN: ").strip()

        if not new_pin.isdigit():
            print("PIN must contain only numbers!")
            continue

        if len(new_pin) != 4:
            print(" PIN Must be 4 digits! ")
            continue

        confirm_pin = input("Enter Confirm PIN: ").strip()
        
        if confirm_pin != new_pin:
            print("PIN doesn't mathc!")
            continue
        
        user['pin'] = new_pin
        save_account(islami_bank)

        print("PIN Changed")
        break


def change_name(user, islami_bank):

    while True:

        old_pin = input("Enter your PIN: ")

        if old_pin != user['pin']:
            print("Enter valid PIN")
            continue

        new_name = input("Enter new Name: ".title()).strip().lower()
        
        user['name'] = new_name
        save_account(islami_bank)
        print("Name Changed")
        break


def change_nid(user, islami_bank):
    
    while True:
        old_pin = input("Enter your PIN: ")

        if old_pin != user['pin']:
            print("Invalid PIN")
            continue

        name = input("Enter your Name: ").strip().lower()
        if name != user['name']:
            print("Invalid Name")
            continue
        
        new_nid = input("Enter new NID: ")

        if not new_nid.isdigit():
            print("NID contain only numbers!")
            continue

        elif len(new_nid) != 10:
            print("NID must contain 10 digits!")
            continue

        user['nid'] =  new_nid
        save_account(islami_bank)
        print("NID changed successfully!")
        break


def check_account_details(user):

    print("\n=========Look up details===========\n")
    print(f"Name:           {user['name'].title()}")
    print(f"NID:            {user['nid']}")
    print(f"Account Number: {user['account_number']}")
    print(f"Balance:        {user['balance']}")
    print(f"Status:         {user['status']}")
    print(f"Account type:   {user['account_type']}")
    print(f"Created Date:   {user['created_date']}")


def bank_statement(user):

    print("\n==========BANK STATEMENT=============\n")
    if not user['user_statement']:
        print("No transition History found.")
        return


    print(f"\nAccount Holder: {user['name']}")
    print(f"Account Number: {user['account_number']}\n")
    print("-" * 50)
 
    for transition in user['user_statement']:
        print(transition)

    print("-" * 50)
    print(f"Current Balance: ৳ {user['balance']:,}")


def home_menu():
    pass


def closed():
    print("Goodbye!")      


if __name__ == "__main__":
    main()


    
            