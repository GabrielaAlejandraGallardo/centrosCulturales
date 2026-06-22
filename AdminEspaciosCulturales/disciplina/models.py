from django.db import models
from lugar.models import Lugar
from profesor.models import Profesor



class Disciplina(models.Model):
    id_disciplina = models.AutoField(primary_key=True)
    description = models.TextField(max_length=200)
    id_profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE, null=True, blank=True)
    id_lugar = models.ForeignKey(Lugar, on_delete=models.CASCADE, null=True, blank=True   )
    horario = models.CharField(max_length=100)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()

    def __str__(self):
        return f"Disciplina {self.id_disciplina} - {self.description}"