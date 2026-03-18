from django.contrib import admin
from .models import Visitor

@admin.register(Visitor)
class VisitoAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "visiting_flat", "entry_time", "exit_time")
    search_fields = ("name", "phone")
    list_filter = ("visiting_flat",)