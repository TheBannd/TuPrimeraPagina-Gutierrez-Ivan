from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio),
    path('autor/', views.crear_autor),
    path('libro/', views.crear_libro),
    path('editorial/', views.crear_editorial),
    path('buscar/', views.buscar_autor),
]
