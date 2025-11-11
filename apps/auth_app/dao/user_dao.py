# apps/users/dao/user_dao.py
from typing import Optional
from django.utils import timezone
from apps.users.models import User, UserAccount, UserProfile, UserLogs
from django.db import transaction
from django.core.exceptions import ObjectDoesNotExist
from apps.users.models import User, UserLogs


class UserDAO:
    @staticmethod
    def get_by_email(email: str) -> Optional[User]:
        return User.objects.filter(email=email).first()

    @staticmethod
    def get_by_contact(contact: str) -> Optional[User]:
        return User.objects.filter(contact_number=contact).first()

    @staticmethod
    @transaction.atomic
    def create_user(first_name: str, last_name: str, email: str, contact_number: str,
                    username: str = None, role: str = "member") -> User:
        if username is None:
            # fallback username if none provided: email localpart
            username = email.split("@")[0]
        user = User.objects.create(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            contact_number=contact_number,
            role=role
        )
        return user

    @staticmethod
    def create_user_account(user: User, password_hash: str, is_active: bool = True) -> UserAccount:
        return UserAccount.objects.create(user=user, password=password_hash, is_active=is_active)

    @staticmethod
    def create_profile(user: User) -> UserProfile:
        return UserProfile.objects.create(user=user)

    @staticmethod
    def log_user_status(user: User, status: str, remarks: str = "") -> UserLogs:
        return UserLogs.objects.create(user=user, status=status, timestamp=timezone.now())

    @staticmethod
    def get_user_by_id(user_id):
        try:
            return User.objects.get(id=user_id)
        except ObjectDoesNotExist:
            return None

    @staticmethod
    def mark_user_verified(user):
        user_log = UserDAO.get_user_verification(user)
        user_log.save(update_fields=["status", "updated_at"])
        return user_log

    @staticmethod
    def log_verification(user):
        UserLogs.objects.create(user=user, status="verified")

    @staticmethod
    def get_user_verification(user):
        return UserLogs.objects.get(user=user)
    
