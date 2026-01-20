from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'products', views.ProductViewSet)
router.register(r'orders', views.OrderViewSet)
router.register(r'stock', views.StockViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/health/', views.health_check),
]
