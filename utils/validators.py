import re
from django.core.exceptions import ValidationError
from django.core.validators import validate_email as django_validate_email
from django.contrib.auth import get_user_model

User = get_user_model()


def validate_only_characters(value: str):
    """Allow only alphabets (A-Z or a-z)."""
    if not re.match(r'^[A-Za-z]+$', value):
        raise ValidationError("This field should contain only alphabetic characters.")
    return value


def validate_digits_only(value: str):
    """Ensure the value contains only digits."""
    if not re.match(r'^\d+$', value):
        raise ValidationError("This field should contain only digits.")
    return value


def validate_email_format(value: str):
    """Check if email format is valid."""
    try:
        django_validate_email(value)
    except ValidationError:
        raise ValidationError("Invalid email format.")
    return value


def validate_user_exists(email: str = None, contact_number: str = None):
    """Check if a user already exists by email or contact number."""
    if email and User.objects.filter(email=email).exists():
        raise ValidationError("A user with this email already exists.")
    if contact_number and User.objects.filter(contact_number=contact_number).exists():
        raise ValidationError("A user with this contact number already exists.")
    return True
