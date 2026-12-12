from django.db import models
from enum import Enum

from addons.mixins import TimeStampMixin


class CompanyAdminStatus(Enum):
    INVITED = "Invited"
    ACTIVE = "Active"
    INACTIVE = "Inactive"
    SUSPENDED = "Suspended"


class CompanyAdmin(TimeStampMixin, models.Model):
    user = models.OneToOneField(
        'users.CustomUser',
        primary_key=True,
        on_delete=models.CASCADE,
        related_name='company_admin_profile',
    )
    company = models.ForeignKey(
        "companies.Company",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='company_admin_profile',
    )
    post = models.CharField(max_length=220, null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=[(status.value, status.name) for status in CompanyAdminStatus],
        default=CompanyAdminStatus.INVITED.value,
    )

    class Meta:
        db_table = 'company_admins'
        verbose_name = "Company Admin"
        verbose_name_plural = "Company Admins"

    def __str__(self):
        return f"{self.user.email}"
