from rest_framework import serializers
from .models import Especie, Marca, Mascota, Vehiculo

class EspecieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Especie
        fields = ["id", "nombre"]

class MascotaSerializer(serializers.ModelSerializer):
    especie_nombre = serializers.CharField(source="especie.nombre", read_only=True)

    class Meta:
        model = Mascota
        fields = ["id", "especie", "especie_nombre", "chip", "peso", "edad", "estado"]

