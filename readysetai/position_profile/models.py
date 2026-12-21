from django.db import models
from addons.mixins import TimeStampMixin


class PositionProfile(TimeStampMixin):
    name = models.CharField(max_length=500)
    description = models.TextField(max_length=3000)
    position_overview = models.TextField(
        max_length=5000, blank=True, null=True
    )
    responsibilities = models.TextField(max_length=3000)
    required_skills = models.TextField(max_length=3000)
    competencies = models.TextField(max_length=3000)
    work_task_examples = models.TextField(
        max_length=3000, blank=True, null=True
    )
    created_by = models.ForeignKey(
        "users.CustomUser",
        on_delete=models.SET_NULL,
        null=True,
        related_name="created_by_user",
    )

    class Meta:
        db_table = "position_profiles"
        verbose_name = "Position Profile"
        verbose_name_plural = "Position Profiles"

    def __str__(self):
        return self.name


class MandatoryCriteria(TimeStampMixin):
    position_profile = models.ForeignKey(
        PositionProfile,
        on_delete=models.CASCADE,
        related_name="mandatory_criteria",
    )
    name = models.CharField(max_length=500)
    description = models.TextField(max_length=3000)

    class Meta:
        db_table = "mandatory_criteria"
        verbose_name = "Mandatory Criteria"
        verbose_name_plural = "Mandatory Criteria"

    def __str__(self):
        return self.name


class CriticalBlocker(TimeStampMixin):
    position_profile = models.ForeignKey(
        PositionProfile,
        on_delete=models.CASCADE,
        related_name="critical_blockers",
    )
    name = models.CharField(max_length=500)
    description = models.TextField(max_length=3000)

    class Meta:
        db_table = "critical_blockers"
        verbose_name = "Critical Blocker"
        verbose_name_plural = "Critical Blockers"

    def __str__(self):
        return self.name
