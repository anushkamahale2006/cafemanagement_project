from django.contrib import admin

from .models import Cafe, MenuItem


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1


@admin.register(Cafe)
class CafeAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "opening_time", "closing_time")
    search_fields = ("name", "location")
    inlines = [MenuItemInline]


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("name", "cafe", "price")
    list_filter = ("cafe",)
    search_fields = ("name", "cafe__name")
