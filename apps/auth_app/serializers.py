from rest_framework import serializers

class UserRegistrationSerializer(serializers.Serializer):
    first_name = serializers.CharField(max_length=50)
    last_name = serializers.CharField(max_length=50)
    email = serializers.EmailField()
    contact_number = serializers.CharField(max_length=10)
    password = serializers.CharField(write_only=True, min_length=8)
    username = serializers.CharField(max_length=50, required=False, allow_blank=True)
    role = serializers.ChoiceField(choices=[('admin','Admin'),('manager','Manager'),('member','Member')], default='member', required=False)
    created_by = serializers.CharField(max_length=100, required=False, allow_blank=True)

    # no create/save here — serializer is just request validation (DTO constructed in view)
