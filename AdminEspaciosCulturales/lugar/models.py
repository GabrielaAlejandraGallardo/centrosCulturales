from django.db import models


class Supervisor(models.Model):
    id_supervisor = models.AutoField(primary_key=True)
    nombre_apellido = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre_apellido


class Lugar(models.Model):
    id_lugar = models.AutoField(primary_key=True)
    descripcion = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    localidad = models.CharField(max_length=100)
    id_supervisor = models.ForeignKey(
        Supervisor, on_delete=models.CASCADE, null=True, blank=True
    )

    def __str__(self):
        return self.descripcion
