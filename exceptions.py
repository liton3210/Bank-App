"""
exceptions.py

Custom execptions for the app. Catching a specific exception (e. g. 
InvalidCredentialsError) instead of generic Exception makes error handling 
explicit -- the caller knows exactly what went wrong.
"""

class AppError(Exception):
    """ Base class for all application-specific errors."""


class UserAlreadyExistsError(AppError):
    """ Raised when the NID  or account already exists (future use)."""


class InvalidCredentialsError(AppError):
    """ Raised when account number / PIN  combination is wrong."""


class AccountNotFoundError(AppError):
    """ Raised when a refernced account number does not exist."""

class ValidationError(AppError):
    """ Raised when input fails a validation rule (e. g. negative amount.)"""