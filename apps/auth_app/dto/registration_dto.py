from dataclasses import dataclass
from typing import Optional
import uuid


@dataclass
class RegistrationRequestDTO:
    first_name: str
    last_name: str
    email: str
    contact_number: str
    password: str
    username: Optional[str] = None
    role: Optional[str] = "member"
    created_by: Optional[str] = None


@dataclass
class RegistrationResponseDTO:
    user_id: uuid.UUID
    email: str
    username: Optional[str]
    role: str
    is_verified: bool = False
    message: str = "User registered successfully"
