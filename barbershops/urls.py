from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BarberShopViewSet, BarberShopListView

router = DefaultRouter()
router.register(r'api/barbershops', BarberShopViewSet, basename='barbershop')

urlpatterns = [
    path('', BarberShopListView.as_view(), name='barbershop-list'),
    path('', include(router.urls)),
]
