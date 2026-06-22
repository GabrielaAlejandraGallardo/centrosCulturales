from django.conf import settings
from django.conf.urls.static import static
from . import views
from django.urls import path


urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("inicio/", views.inicio, name="inicio"),
    path(
        "disciplina/lista_disciplina/", views.lista_disciplina, name="lista_disciplina"
    ),
    path("disciplina/alta_disciplina/", views.alta_disciplina, name="alta_disciplina"),
    path(
        "disciplina/eliminacion_disciplina/<int:id_disciplina>/",
        views.eliminacion_disciplina,
        name="eliminacion_disciplina",
    ),
    path(
        "disciplina/modificaciones_disciplina/<int:id_disciplina>/",
        views.modificaciones_disciplina,
        name="modificaciones_disciplina",
    ),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
