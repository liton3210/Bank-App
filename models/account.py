"""
account.py


Defines the Account data structure used across the application. Using  a dataclass
of a plain dict gives type-checking, IDE autocomplete, and a single source of 
truth for what fields an account has.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class Account:
    name: str
    nid: str
    account_number: int
    pin_hash: str
    salt: str
    balance: int = 0
    status: str = "Active"
    account_type: str = "savings"
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))
    statement: List[str] = field(default_factory=list)


    def to_dict(self) -> dict:
        return  {
            "name": self.name,
            "nid": self.nid,
            "account_number": self.account_number,
            "pin_hash": self.pin_hash,
            "salt": self.salt,
            "balance": self.balance,
            "status": self.status,
            "account_type": self.account_type,
            "created_at": self.created_at,
            "statement": self.statement

        }


    @staticmethod
    def from_dict(data: dict) -> "Account":
        return Account(
            name=data["name"],
            nid=data["nid"],
            account_number=data["account_number"],
            pin_hash=data["pin_hash"],
            salt=data["salt"],
            balance=data.get("balance",0),
            status=data.get("status", "Active"),
            account_type=data.get("account_type", "savings"),
            created_at=data.get("created_at"),
            statement=data.get("statement", [])
        )