from django.contrib import admin

from .models import Profesor, Especialidad


@admin.register(Especialidad)
class EspecialidadAdmin(admin.ModelAdmin):
    list_display = ("id_especialidad", "nombre_especialidad")


@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = (
        "id_profesor",
        "dni",
        "nombre_apellido",
        "contacto",
        "email",
    )
    list_filter = ("id_especialidad",)
    search_fields = ("nombre_apellido", "email", "dni")
