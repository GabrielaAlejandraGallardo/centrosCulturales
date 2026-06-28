from collections import defaultdict
from tempfile import template
from urllib import request
from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from django.db.models import Q
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import redirect, render
from django.template import loader
from django.urls import reverse
from django.shortcuts import render
from matplotlib.style import context
from .models import *


# Create your views here.
def inicio(request):
    return render(request, "pagina_base/inicio.html")


# funciones para lugar
def lista_lugar(request):
    lugares = Lugar.objects.all()
    return render(request, "lista_lugar.html", {"lugares": lugares})


def alta_lugar(request):
    if request.method == "POST":
        descripcion = request.POST.get("descripcion")
        if descripcion:  # Validación básica
            lugar = Lugar(descripcion=descripcion)
            lugar.save()
        return redirect("lista_lugar")  # Redirige a la vista que lista lugares

    # Si es GET, mostramos el formulario con supervisores
    supervisores = Supervisor.objects.all()
    return render(request, "alta_lugar.html", {"supervisores": supervisores})


def eliminacion_lugar(request, id_lugar):
    lugar = Lugar.objects.get(id_lugar=id_lugar)

    if request.method == "POST":
        lugar.delete()
        return redirect("lista_lugar")

    return render(request, "elimina_lugar.html", {"lugar": lugar})


def modificaciones_lugar(request, id_lugar):
    lugar = Lugar.objects.get(id_lugar=id_lugar)

    if request.method == "POST":
        descripcion = request.POST.get("descripcion")
        if descripcion:
            lugar.descripcion = descripcion
            lugar.save()
        return redirect("lista_lugar")

    return render(request, "modificacion_lugar.html", {"lugar": lugar})


# funciones para Supervisor
def lista_supervisor(request):
    supervisores = Supervisor.objects.all()
    return render(request, "lista_supervisor.html", {"supervisores": supervisores})


def alta_supervisor(request):
    # En GET mostramos el formulario
    if request.method == "POST":
        nombre_apellido = request.POST.get("nombre_apellido")
        contacto = request.POST.get("contacto")

        if nombre_apellido and contacto:  # Validación básica
            nuevo_supervisor = Supervisor(
                nombre_apellido=nombre_apellido, contacto=contacto
            )
            nuevo_supervisor.save()

        return redirect(
            "lista_supervisor"
        )  # Redirige a la vista que lista supervisores

    return render(request, "alta_supervisor.html")


def eliminacion_supervisor(request, id_supervisor):
    supervisor = Supervisor.objects.get(id_supervisor=id_supervisor)
    if request.method == "POST":
        supervisor.delete()
        return redirect("lista_supervisor")
    return render(request, "elimina_supervisor.html", {"supervisor": supervisor})


def modificacion_supervisor(request, id_supervisor):
    supervisor = Supervisor.objects.get(id_supervisor=id_supervisor)
    if request.method == "POST":
        nombre_apellido = request.POST.get("nombre_apellido")
        contacto = request.POST.get("contacto")
        if nombre_apellido and contacto:
            supervisor.nombre_apellido = nombre_apellido
            supervisor.contacto = contacto
            supervisor.save()
        return redirect("lista_supervisor")
    return render(request, "modificacion_supervisor.html", {"supervisor": supervisor})
