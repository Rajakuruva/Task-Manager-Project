from django.contrib.auth.hashers import make_password
from django.core.exceptions import ValidationError
from dto.registration_dto import RegistrationRequestDTO, RegistrationResponseDTO
from validators import *
from dao.user_dao import UserDAO
from serializers import UserRegistrationSerializer


class RegistrationService:
    """
    Handles all registration business logic.
    """
    @staticmethod
    def _registration_validations(request_dto):
        validate_registration_data(
            request_dto.first_name,
            request_dto.last_name,
            request_dto.email,
            request_dto.contact_number
        )
        validate_user_email_existance(email=request_dto.email)
        validate_user_contact_number_existance(contact_number=request_dto.contact_number)
    
    @staticmethod
    def register_user(request_dto: RegistrationRequestDTO) -> RegistrationResponseDTO:
        RegistrationService._registration_validations(request_dto)

        user_data = {
            "first_name": request_dto.first_name,
            "last_name": request_dto.last_name,
            "email": request_dto.email,
            "contact_number": request_dto.contact_number,
            "username": request_dto.username,
            "role": request_dto.role,
            "password": make_password(request_dto.password)
        }

        serializer = UserRegistrationSerializer(data=user_data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        UserDAO.log_user_status(user=user, status='registered', remarks='Self registration')

        return RegistrationResponseDTO(
            user_id=user.id,
            email=user.email,
            username=user.username,
            role=user.role,
            is_verified=False,
            message="User registered successfully. Verification pending."
        )
