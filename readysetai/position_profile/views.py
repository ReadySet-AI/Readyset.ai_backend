from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from position_profile.serializers import (
    PositionProfileSerializer,
    PositionProfileCreateSerializer,
)
from addons.permissions import IsCompanyAdmin, IsMentor


class PositionProfileView(APIView):
    serializer_class = PositionProfileCreateSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        match self.request.method:
            case "POST":
                classes = [IsCompanyAdmin]
            case "GET" | "PUT" | "PATCH":
                classes = [IsCompanyAdmin | IsMentor]
            case "DELETE":
                classes = [IsCompanyAdmin]
            case _:
                classes = [IsAuthenticated]

        return [permission() for permission in classes]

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
