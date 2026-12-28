from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from position_profile.serializers import (
    PositionProfileSerializer,
    PositionProfileCreateSerializer,
)


class PositionProfileView(APIView):
    serializer_class = PositionProfileCreateSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():
            serializer.validated_data["created_by"] = request.user
            serializer.save()

            return Response(
                PositionProfileSerializer(serializer.instance).data,
                status=status.HTTP_201_CREATED,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )
