"""
security.py


Handles PIN hashing and verification.
We NEVER store a PIN  in plain text. If acounts.json ever leaks, plain text PINs
would expose every account instantly.

Uses PBKDF-2-HMAC-SHA256 with a random salt per account -- a standard, 
dependency-free way to hash secrets securely in python.
"""

import hashlib
import os


_ITERATIONS = 200_00


def generate_salt() -> str:
    """ Generate a random salt, unique per account."""
    return os.urandom(16).hex()


def hash_pin(pin: str, salt: str) -> str:
    """ Hash a PIN with the given salt using PBKDF2-HMAC-SHA256"""
    dk = hashlib.pbkdf2_hmac(
        "sha256",
        pin.encode("utf-8"),
        bytes.fromhex(salt),
        _ITERATIONS
    )
    return dk.hex()

def verify_pin(pin: str, salt: str, expected_hash: str) -> bool:
    """ Check whether a given PIN matches the stored hash."""
    return hash_pin(pin, salt) == expected_hash


    