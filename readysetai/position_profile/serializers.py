from rest_framework import serializers
from django.db import transaction
from position_profile.models import PositionProfile
from django.core.exceptions import ObjectDoesNotExist

from users.serializers import CustomUserSerializer


class PositionProfileSerializer(serializers.ModelSerializer):
    created_by = CustomUserSerializer(read_only=True)

    class Meta:
        model = PositionProfile
        fields = (
            'id',
            'name',
            'description',
            'position_overview',
            'responsibilities',
            'required_skills',
            'competencies',
            'work_task_examples',
            'created_by',
        )
        read_only_fields = ('id', 'created_by')


class PositionProfileCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PositionProfile
        fields = (
            'name',
            'description',
            'position_overview',
            'responsibilities',
            'required_skills',
            'competencies',
            'work_task_examples',
        )
