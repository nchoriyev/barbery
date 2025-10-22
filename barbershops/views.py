from rest_framework import viewsets, permissions, generics
from .models import BarberShop
from django.views.generic import ListView
from .serializers import BarberShopSerializer

class BarberShopViewSet(viewsets.ModelViewSet):
    queryset = BarberShop.objects.all().order_by('-created_at')
    serializer_class = BarberShopSerializer
    permission_classes = [permissions.AllowAny]

class BarberShopListView(ListView):
    model = BarberShop
    template_name = 'barbershops/index.html'
    context_object_name = 'barbershops'
    ordering = ['-created_at']