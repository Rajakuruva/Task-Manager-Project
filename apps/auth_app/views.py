from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .dto.registration_dto import RegistrationRequestDTO
from .services.registration_service import RegistrationService


class UserRegistrationView(APIView):
    """
    View handles only request parsing and response formatting.
    """

    def post(self, request):
        try:
            request_dto = RegistrationRequestDTO(request.data)
            response_dto = RegistrationService.register_user(request_dto)
            return Response({
                "status": "success",
                "message": response_dto.message,
                "data": {
                    "user_id": str(response_dto.user_id),
                    "email": response_dto.email,
                    "username": response_dto.username,
                    "role": response_dto.role,
                    "is_verified": response_dto.is_verified,
                }
            }, status=status.HTTP_201_CREATED)

        except ValueError as e:
            return Response({"status": "error", "message": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response({"status": "error", "message": f"Unexpected error: {str(e)}"},
                            status=status.HTTP_500_INTERNAL_SERVER_ERROR)
