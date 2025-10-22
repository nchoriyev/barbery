from django.contrib import admin
from .models import BarberShop


@admin.register(BarberShop)
class BarberShopAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "owner", "rating", "years_active", "total_customers")
