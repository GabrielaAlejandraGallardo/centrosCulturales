from django.contrib import admin

# Register your models here.
from .models import Lugar, Disciplina

admin.site.register(Disciplina)
admin.site.register(Lugar)
