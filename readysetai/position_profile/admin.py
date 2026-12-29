from django.contrib import admin
from position_profile.models import (
    PositionProfile,
    MandatoryCriteria,
    CriticalBlocker,
)

admin.site.register(PositionProfile)
# admin.site.register(MandatoryCriteria)
# admin.site.register(CriticalBlocker)
