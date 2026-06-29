from django.shortcuts import render, redirect
from .models import *

from disciplina.models import (
    Disciplina,
    Lugar,
    Profesor,
)

from django.conf import settings

from django.utils import timezone
from datetime import timedelta
from django.db.models import Sum
from django.db.models import Sum, Count


# --- Disciplinas


def inicio(request):
    return render(request, "pagina_base/inicio.html")


def lista_disciplina(request):
    disciplinas = Disciplina.objects.all()
    return render(request, "lista_disciplina.html", {"disciplinas": disciplinas})


def alta_disciplina(request):
    if request.method == "POST":
        description = request.POST.get("description")
        # En el formulario el select usa name="profesor" y name="lugar"
        profesor = request.POST.get("profesor")
        lugar = request.POST.get("lugar")
        horario = request.POST.get("horario")
        fecha_inicio = request.POST.get("fecha_inicio")
        fecha_fin = request.POST.get("fecha_fin")

        disciplina = Disciplina(
            description=description,
            id_lugar_id=lugar,
            id_profesor_id=profesor,
            horario=horario,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
        )
        disciplina.save()
        return redirect("lista_disciplina")

    lugar = Lugar.objects.all()
    profesor = Profesor.objects.all()

    return render(
        request,
        "alta_disciplina.html",
        {
            "lugares": lugar,
            "profesores": profesor,
        },
    )


def eliminacion_disciplina(request, id_disciplina):
    disciplina = Disciplina.objects.get(id_disciplina=id_disciplina)
    if request.method == "POST":
        disciplina.delete()
        return redirect("lista_disciplina")
    return render(request, "elimina_disciplina.html", {"disciplina": disciplina})


def modificaciones_disciplina(request, id_disciplina):
    disciplina = Disciplina.objects.get(id_disciplina=id_disciplina)
    if request.method == "POST":
        disciplina.description = request.POST.get("description")
        disciplina.id_lugar_id = request.POST.get("id_lugar")
        disciplina.id_profesor_id = request.POST.get("id_profesor")
        disciplina.horario = request.POST.get("horario")
        disciplina.fecha_inicio = request.POST.get("fecha_inicio")
        disciplina.fecha_fin = request.POST.get("fecha_fin")

        disciplina.save()
        return redirect("lista_disciplina")

    lugar = Lugar.objects.all()
    profesor = Profesor.objects.all()

    return render(
        request,
        "modificacion_disciplina.html",
        {
            "disciplina": disciplina,
            "lugares": lugar,
            "profesores": profesor,
        },
    )
