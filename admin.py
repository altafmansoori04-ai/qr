from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Enquiry

@admin.register(Enquiry)
class EnquiryAdmin(ImportExportModelAdmin):
    list_display = (
        "id",
        "name",
        "email",
        "phone",
        "course",
        "qualification",
        "created_at",
    )

    search_fields = ("name", "phone", "email")
    list_filter = ("course", "created_at")
    ordering = ("-created_at",)
