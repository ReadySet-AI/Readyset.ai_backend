from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from django.utils.encoding import force_str
from django.utils.http import urlsafe_base64_decode
from django.contrib.auth.tokens import default_token_generator

from newcomer.models import NewcomerStatus, Newcomer
from mentors.models import MentorStatus, Mentor
from company_admin.models import CompanyAdminStatus, CompanyAdmin
from users.models import CustomUser
from django.core.exceptions import ObjectDoesNotExist

from rest_framework_simplejwt.tokens import RefreshToken

PROFILE_STATUS_MAP = {
    Newcomer._meta.get_field(
        'user'
    ).remote_field.related_name: NewcomerStatus.READY.value,
    Mentor._meta.get_field(
        'user'
    ).remote_field.related_name: MentorStatus.ACTIVE.value,
    CompanyAdmin._meta.get_field(
        'user'
    ).remote_field.related_name: CompanyAdminStatus.ACTIVE.value,
}


class ActivateUserSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()
    password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True, min_length=8)

    def validate(self, data):
        data["password"] = data.get("password", "").replace(" ", "")
        data["confirm_password"] = data.get("confirm_password", "").replace(
            " ", ""
        )

        if data["password"] != data["confirm_password"]:
            raise serializers.ValidationError(
                {"password": "Password fields didn't match."}
            )

        try:
            validate_password(data["password"])
            validate_password(data["confirm_password"])
        except serializers.ValidationError as e:
            raise serializers.ValidationError({"password": e.messages})

        try:
            user_id = force_str(urlsafe_base64_decode(data["uid"]))
            user = CustomUser.objects.get(pk=user_id)
        except (TypeError, ValueError, OverflowError, CustomUser.DoesNotExist):
            raise serializers.ValidationError({"uid": "Link is invalid"})

        if not default_token_generator.check_token(user, data["token"]):
            raise serializers.ValidationError(
                {"token": "Token is invalid or has expired."}
            )

        data['user'] = user

        return data

    def create(self, validated_data):
        password = validated_data["password"]
        user = validated_data["user"]

        with transaction.atomic():
            for profile, status in PROFILE_STATUS_MAP.items():
                try:
                    _profile = getattr(user, profile)
                    _profile.status = status
                    _profile.save(update_fields=["status"])
                except ObjectDoesNotExist:
                    pass

            user.set_password(password)
            user.is_active = True
            user.save(update_fields=["password", "is_active"])

        return user


class CustomObtainTokenSerializer(serializers.Serializer):
    email = serializers.EmailField(write_only=True)
    password = serializers.CharField(write_only=True, min_length=8)

    access = serializers.CharField(read_only=True)
    refresh = serializers.CharField(read_only=True)

    def validate(self, attrs):
        email = attrs.get("email").lower().strip()
        password = attrs.get("password")

        if not email or not password:
            raise serializers.ValidationError(
                {"detail": "Both email and password are required"}
            )

        try:
            user = CustomUser.objects.filter(is_active=True).get(
                email__iexact=email
            )
        except CustomUser.DoesNotExist:
            raise serializers.ValidationError(
                {"detail": "No active account found with given credentials"}
            )

        if not user.check_password(password):
            raise serializers.ValidationError({"detail": "Invalid password"})

        for profile, status in PROFILE_STATUS_MAP.items():
            try:
                _profile = getattr(user, profile)
            except ObjectDoesNotExist:
                continue

            if _profile.status != status:
                raise serializers.ValidationError(
                    {
                        "detail": (
                            f"{profile.replace("_", " ").title()} account is not {status.lower()}"
                        )
                    }
                )

        refresh = RefreshToken.for_user(user)

        return {
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        }


class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = (
            "id",
            "email",
            "first_name",
            "last_name",
            "is_active",
            "is_staff",
            "is_superuser",
            "date_joined",
        )
        read_only_fields = (
            "id",
            "is_active",
            "is_staff",
            "is_superuser",
            "date_joined",
        )
