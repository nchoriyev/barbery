from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class BarberShop(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="barbershops")
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    image = models.ImageField(upload_to="barbershops/")

    # location
    location_lat = models.FloatField()
    location_lng = models.FloatField()

    # statistik ma’lumotlar
    years_active = models.PositiveIntegerField(default=0, help_text="Necha yildan beri faoliyat yuritmoqda")
    total_customers = models.PositiveIntegerField(default=0, help_text="Xizmat ko‘rsatilgan mijozlar soni")
    services_count = models.PositiveIntegerField(default=0, help_text="Xizmat turlari soni (avto-update)")

    # narx va sifat haqida umumiy baho
    rating = models.FloatField(default=0.0)

    # qo‘shimcha
    opening_hours = models.CharField(max_length=255, blank=True, null=True, help_text="Ish vaqtlari: Masalan, 09:00 - 21:00")
    contact_phone = models.CharField(max_length=20, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)
    telegram = models.URLField(blank=True, null=True)
    facebook = models.URLField(blank=True, null=True)
    youtube = models.URLField(blank=True, null=True)


    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.owner.username})"

