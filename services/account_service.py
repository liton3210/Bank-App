"""
account_service.py

Core business logic for bank accounts: creating accounts, loggin in and handlig
transaction. This layer knows nothing about the terminal (input/print) -- it 
only works with A   ccount objects and the storage and security modules. That 
separation is what makes this reusable later (e. g. in a web app) without 
rewriting the logic.
"""


import logging
import random


from models.account import Account
from storage.file_storage import save_accounts, load_accounts
from security import generate_salt, hash_pin, verify_pin
from exceptions import AccountNotFoundError, InvalidCredentialsError, ValidationError


logger = logging.getLogger(__name__)


def _generate_account_number(existing_accounts: list[Account]) -> int:
    """ Generate a random 9-digit account number that isn't already taken."""
    existing_numbers = {acc.account_number for acc in existing_accounts}
    while True:
        number = random.randint(100_000_000, 999_999_999)
        if number not in existing_numbers:
            return number

def create_account(name: str, nid: str, pin: str) -> Account:
    """ Create a new account and persist it. Returns the created Account"""
    accounts =  load_accounts()


    salt = generate_salt()
    pin_hash = hash_pin(pin, salt)
    account_number = _generate_account_number(accounts)

    new_account = Account(
        name = name,
        nid = nid,
        account_number = account_number,
        pin_hash = pin_hash,
        salt = salt
    )

    accounts.append(new_account)
    save_accounts(accounts)

    logger.info("New account created: %s", account_number)
    return new_account


def find_account_by_number(accounts: list[Account], account_number: int) -> Account | None:
    """ Find an account by number. Rtruns None if not found."""
    for acc in accounts:
        if acc.account_number == account_number:
            return acc
        return None

def login_account(account_number: int, pin: str) -> Account:
    """ Verify credentials and return the matching Account.
    Raises InvalidCredentialsError if the account doesn't exist or the PIN is 
    wrong.
    """

    accounts = load_accounts()
    account = find_account_by_number(accounts, account_number)

    if account is None or not verify_pin(pin, account.salt, account.pin_hash):
        raise InvalidCredentialsError ("Invalid account number or PIN.")

    logger.info("Account logged in : %s", account_number)
    return account

def deposit (account_number: int, amount: int) -> Account:
    """ Add amount to the acount's balance and persist the change. """
    if amount <= 0:
        raise ValidationError("Deposit amount must be positive.")

    
    accounts = load_accounts()
    account = find_account_by_number(accounts, account_number)

    if account is None:
        raise AccountNotFoundError("Account not found.")


    account.balance += amount
    account.statement.append(f"Depost | +{amount:,}")


    save_accounts(accounts)
    logger.info("Deposit of %s to account %s", amount, account.account_number )
    return account


def withdraw(account_number: int, amount: int) -> Account:
    """ Sbtract amount from the account's  balance and persist the change."""
    if amount <= 0:
        raise ValidationError("Withdra amount must be  positive.")


    accounts = load_accounts()
    account = find_account_by_number(accounts, account_number)


    if account is None:
        raise AccountNotFoundError("Account not found.")


    if amount > account.balance:
        raise ValidationError("Insufficient balance.")

    account.balance -= amount
    account.statement.append(f"Withdraw | -{amount:,}")

    save_accounts(accounts)
    logger.info("Withdraw of %s from account %s", amount, account_number)
    return account
    

def transfer (from_account_number: int, to_account_number: int, amount: int ) -> Account
    """Move amount from one account to another and persist both changes."""

    if amount <= 0:
        raise ValidationError("Transfer amount must be positive.")

    if from_account_number == to_account_number:
        raise ValidationError("Cannot transfer to you own account.")

    accounts = load_accounts()
    sender = find_account_by_number(accounts, from_account_number)
    receiver = find_account_by_number(accounts, to_account_number)

    if sender is None or receiver is None:
        raise AccountNotFoundError ("Sender or receiver account not found.")

    if amount > sender.balance:
        raise ValidationError("Insufficient balance.")

    sender.balance-=amount
    sender.statement.append(f"Transfer to {to_account_number} | -{amount:,}")


    receiver.balance += amount
    receiver.statement.append(f"Transfer from {from_account_number} | +{amount:,}")

    save_accounts(accounts)
    logger.info("Transfer of %s from %s to %s", amount, from_account_number, to_account_number)
    return sender