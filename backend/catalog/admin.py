from django.contrib import admin

from .models import Component


@admin.register(Component)
class ComponentAdmin(admin.ModelAdmin):
    list_display = ("id", "category", "name", "price")
    list_filter = ("category",)
    search_fields = ("name",)
    ordering = ("category", "price")
