from django.shortcuts import get_object_or_404, redirect, render

from disciplina.models import Disciplina

from .models import Profesor, Especialidad


# Create your views here.
def inicio(request):
    return render(request, "pagina_base/inicio.html")


def lista_profesores(request):
    profesores = Profesor.objects.all()
    return render(request, "lista_profesor.html", {"profesores": profesores})


def alta_profesores(request):
    if request.method == "POST":
        # Campos esperados por la plantilla `alta_agente.html`
        dni = request.POST["dni"]
        nombre_apellido = request.POST["nombre_apellido"]
        contacto = request.POST["contacto"]
        email = request.POST["email"]
        id_especialidad = request.POST["id_especialidad"]

        # Campos opcionales (por si tu formulario/envío los incluye)
        especialidad = Especialidad.objects.get(id_especialidad=id_especialidad)

        # Si el form incluye deposito, lo asociamos. Si no, evitamos romper.

        profesor_existente = Profesor.objects.filter(dni=dni).first()
        if profesor_existente:
            especialidades = Especialidad.objects.all()
            return render(
                request,
                "alta_profesor.html",
                {
                    "especialidades": especialidades,
                    "error": "Ya existe un profesor con ese DNI.",
                },
                status=400,
            )

        nuevo_profesor = Profesor(
            dni=dni,
            nombre_apellido=nombre_apellido,
            contacto=contacto,
            email=email,
            id_especialidad=especialidad,
        )
        nuevo_profesor.save()
        return redirect("lista_profesores")

    especialidades = Especialidad.objects.all()
    return render(request, "alta_profesor.html", {"especialidades": especialidades})


def eliminacion_profesores(request, id_profesor):
    profesor = Profesor.objects.get(id_profesor=id_profesor)
    profesor.delete()
    profesores = Profesor.objects.all()
    return render(request, "lista_profesor.html", {"profesores": profesores})


Especialidad


def modificaciones_profesores(request, id_profesor):
    profesor = get_object_or_404(Profesor, id_profesor=id_profesor)
    especialidades = Especialidad.objects.all()

    if request.method == "POST":
        profesor.dni = request.POST["dni"]
        profesor.nombre_apellido = request.POST["nombre_apellido"]
        profesor.contacto = request.POST["contacto"]
        profesor.id_especialidad_id = request.POST["id_especialidad"]
        profesor.email = request.POST["email"]
        profesor.save()
        # ✅ redirige a la lista después de guardar
        return redirect("lista_profesores")

    return render(
        request,
        "modificacion_profesor.html",
        {"profesor": profesor, "especialidades": especialidades},
    )
