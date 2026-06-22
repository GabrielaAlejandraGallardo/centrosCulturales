
from django.conf import settings
from django.conf.urls.static import static

from . import views
from django.urls import path


urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('inicio/', views.inicio, name='inicio'),
    path('lista_profesores/', views.lista_profesores, name='lista_profesores'),
    path('alta_profesores/',views.alta_profesores,name='alta_profesores'),
    path('eliminacion_profesores/<int:id_profesor>/',views.eliminacion_profesores,name='eliminacion_profesores'),
    path('modificaciones_profesores/<int:id_profesor>/',views.modificaciones_profesores,name='modificaciones_profesores')
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
