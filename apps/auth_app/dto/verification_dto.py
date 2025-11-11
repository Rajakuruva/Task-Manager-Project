from dataclasses import dataclass
import uuid

@dataclass
class VerificationRequestDTO:
    user_id: uuid.UUID

@dataclass
class VerificationResponseDTO:
    user_id: uuid.UUID
    email: str
    is_verified: bool
    message: str
