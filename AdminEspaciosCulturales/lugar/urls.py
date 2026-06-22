from django.conf import settings
from django.conf.urls.static import static
from . import views
from django.urls import path


urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('inicio/', views.inicio, name='inicio'),
    path('lugar/lista_lugar/', views.lista_lugar, name='lista_lugar'),
    path('lugar/alta_lugar/', views.alta_lugar, name='alta_lugar'),
    path('lugar/eliminacion_lugar/<int:id_lugar>/', views.eliminacion_lugar, name='eliminacion_lugar'),
    path('lugar/modificaciones_lugar/<int:id_lugar>/', views.modificaciones_lugar, name='modificaciones_lugar'),
    path('lugar/lista_supervisor/', views.lista_supervisor, name='lista_supervisor'),
    path('lugar/alta_supervisor/', views.alta_supervisor, name='alta_supervisor'),
    path('lugar/eliminacion_supervisor/<int:id_supervisor>/', views.eliminacion_supervisor, name='eliminacion_supervisor'),
    path('lugar/modificacion_supervisor/<int:id_supervisor>/', views.modificacion_supervisor, name='modificacion_supervisor'),
 
    
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)