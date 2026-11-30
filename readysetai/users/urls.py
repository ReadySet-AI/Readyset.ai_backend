from django.urls import path
from users.views import ActivateUserView, LoginView

urlpatterns = [
    path(
        "activate/",
        ActivateUserView.as_view(),
        name="activate-user",
    ),
    path(
        "auth/login/",
        LoginView.as_view(),
        name="login",
    ),
]
