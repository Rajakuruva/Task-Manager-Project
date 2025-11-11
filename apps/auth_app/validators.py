# users/validators.py

from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model
from utils.validators import (
    validate_digits_only,
    validate_email_format,
    validate_only_characters
)
from dao.user_dao import UserDAO

# User = get_user_model()


def validate_contact_length(value: str):
    """Ensure contact number is exactly 10 digits."""
    validate_digits_only(value)
    if len(value) != 10:
        raise ValidationError("Contact number must be exactly 10 digits long.")
    return value

def validate_user_email_existance(email:str):
    if UserDAO.get_by_email(email):
        return ValidationError("This email is already registered.")

def validate_user_contact_number_existance(contact_number:str):
    if UserDAO.get_by_contact(contact_number):
        return ValidationError("This email is already registered.")


def validate_unique_user(email: str, contact_number: str):
    """Ensure email and contact number are unique."""
    errors = {}

    if UserDAO.get_by_contact(contact=contact_number):
        errors['contact_number'] = "This contact number is already registered."

    if UserDAO.get_by_email(email):
        errors['email'] = "This email is already registered."

    if errors:
        raise ValidationError(errors)

    return True

def validate_password_strength(value: str):
    """Optional: Enforce strong password policy."""
    if len(value) < 8:
        raise ValidationError("Password must be at least 8 characters long.")
    if not any(char.isdigit() for char in value):
        raise ValidationError("Password must contain at least one digit.")
    if not any(char.isalpha() for char in value):
        raise ValidationError("Password must contain at least one letter.")
    if not any(char in "!@#$%^&*()_+=-[]{};:,.<>?/" for char in value):
        raise ValidationError("Password must contain at least one special character.")
    return value


def validate_registration_data(first_name, last_name, email, contact_number):
    """Run all field-level validations during registration."""
    if first_name:
        validate_only_characters(first_name)
    if last_name:
        validate_only_characters(last_name)
    validate_email_format(email)
    validate_contact_length(contact_number)
    return True


def validate_user_existance(user):
    if not user:
        return ValidationError("User not found.")
    return True
    
def validate_user_already_verified(user):
    user_log = UserDAO.get_user_verification(user=user)
    if user_log.status.lower() !=  "registered" or user_log.status.lower() !=  "approved":
        return ValidationError("User already verified/approved please logn.")
    return True





