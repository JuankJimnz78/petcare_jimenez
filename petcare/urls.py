from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import mascotaViewSet, VehiculoViewSet

router = DefaultRouter()
router.register(r"mascotas", mascotaViewSet, basename="mascotas")
router.register(r"especies", EspecieViewSet, basename="especies")
router.register(r"mascotas", MascotaViewSet, basename="mascotas")

urlpatterns = []
urlpatterns += router.urls