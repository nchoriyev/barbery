# services/admin.py
from django.contrib import admin
from .models import Service

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'barbershop', 'price', 'duration_minutes', 'is_active', 'created_at')
    list_filter = ('barbershop', 'is_active')
    search_fields = ('name', 'barbershop__name')
