from django.db import models

class Especie(models.Model):
    nombre = models.CharField(max_length=120, unique=True)


    def __str__(self):
        return self.nombre

class Mascota(models.Model):
    especie = models.ForeignKey(Especie, on_delete=models.PROTECT, related_name="mascotas")
    chip = models.CharField(max_length=120)
    peso = models.DecimalField(max_digits=5, decimal_places=2)
    edad = models.CharField(max_length=20, unique=True)
    estado = models.BooleanField(max_length=60, blank=True, default="")
    

    def __str__(self):
        return f"{self.especie.nombre} {self.peso} ({self.chip})"
    