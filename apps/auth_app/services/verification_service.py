from django.core.exceptions import ValidationError
from ..dto.verification_dto import VerificationRequestDTO, VerificationResponseDTO
from dao.user_dao import UserDAO
from validators import *


class VerificationService:
    """Business logic for account verification."""

    @staticmethod
    def verify_account(request_dto: VerificationRequestDTO) -> VerificationResponseDTO:
        # 1. Get user
        user = UserDAO.get_user_by_id(request_dto.user_id)

        # 2. Validate
        validate_user_existance(user)
        validate_user_already_verified(user)

        # 3. Mark verified
        user_log = UserDAO.mark_user_verified(user)

        # 4. Log verification
        UserDAO.log_verification(user)

        # 5. Build response DTO
        return VerificationResponseDTO(
            user_id=user.id,
            email=user.email,
            is_verified=user_log.status,
            message="Account verified successfully."
        )
