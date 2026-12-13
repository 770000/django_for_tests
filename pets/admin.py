from django.contrib import admin

from .models import Pet


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "hour", "sleep", "food", "social")
    list_filter = ("hour",)
    search_fields = ("name", "owner__username")
