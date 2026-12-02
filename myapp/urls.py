from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('portada/', views.portada, name='portada'), 
    path ('diccionario/', views.diccionario, name='diccionario'),
    path('diccionario/<int:id_termino>/', views.detalle_termino, name='detalle_termino'),
    path('inicio/', views.inicio, name='inicio'),
    path('addPalabra/', views.addPalabra, name='addPalabra'),
    path('ramasDerecho/', views.ramasDerecho, name='ramasDerecho'),
    path('galeria/', views.galeria, name='galeria'),
    path('nuevas/', views.nuevas, name='nuevas'),
    path('sugerencias/', views.sugerencias, name='sugerencias'),
    path('sugerencias/<int:id_sugerencia>/editar/', views.editar_sugerencia, name='editar_sugerencia'),
    path('sugerencias/<int:id_sugerencia>/eliminar/', views.eliminar_sugerencia, name='eliminar_sugerencia'),
    path('comprobar-palabra/', views.comprobar_palabra, name='comprobar_palabra'),
    path('enviar-sugerencia/', views.enviar_sugerencia, name='enviar_sugerencia'),
]