from django.urls import path
from position_profile.views import PositionProfileView

urlpatterns = [
    path(
        "",
        PositionProfileView.as_view(),
        name="position-profile",
    ),
]
