from django.contrib.auth.models import AnonymousUser
from rest_framework.exceptions import NotAuthenticated
from rest_framework.permissions import BasePermission
from users.models import Roles


class BaseRolePermission(BasePermission):
    role = None

    def get_or_set_cached_user(self, request, original_user):
        if not hasattr(request, "_cached_user"):
            request._cached_user = original_user
        return request._cached_user  # noqa

    def user_authenticated(self, user):
        if isinstance(user, AnonymousUser):
            raise NotAuthenticated()
        return True

    def has_permission(self, request, view):
        user = self.get_or_set_cached_user(request, request.user)
        self.user_authenticated(user)
        return user.role == self.role


class IsCompanyAdmin(BaseRolePermission):
    role = Roles.Company_Admin.name


class IsMentor(BaseRolePermission):
    role = Roles.Mentor.name
