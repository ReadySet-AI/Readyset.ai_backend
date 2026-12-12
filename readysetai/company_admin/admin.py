from django.contrib import admin

from company_admin.models import CompanyAdmin


@admin.register(CompanyAdmin)
class CompanyAdminAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'company',
        'post',
        'status',
        'created_at',
        'updated_at',
    )
    list_display_links = ('user', 'post')
