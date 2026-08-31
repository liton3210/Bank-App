"""
file_storage.py


Handles reading and writing account data to a JSON  file. This is the ONLY 
module that touches the filsystem directly. If we ever switch from JSON to a 
real database (SQLite, etc.) only this file needs to change -- nothing else in 
the project
"""



import logging
import json
import os 
from typing import List

from models.account import Account

logger = logging.getLogger(__name__)

FILE_PATH = "accounts.json"


def load_accounts() -> List[Account]:
    """ Read all accounts from the JSON file. Returns [] if missing/corrupt."""
    if not os.path.exists(FILE_PATH):
        return []

    try:
        with open (FILE_PATH, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        logger.warning("Could not read %s (%s). Starting with empty list. ", FILE_PATH, e)
        return []

    return [Account.from_dict(item) for item in raw_data] 


def save_accounts(accounts: List[Account]) -> None:
    """ Write all accounts to the JSON file using an atomic write."""
    raw_data = [account.to_dict() for account in accounts]

    tmp_path = f"{FILE_PATH}. tmp"

    try:
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(raw_data, f, indent=4, ensure_ascii=False)
        os.replace(tmp_path, FILE_PATH)
    except OSError as e:
        logger.error("Failed to write %s: %s,", FILE_PATH, e)
        raise
