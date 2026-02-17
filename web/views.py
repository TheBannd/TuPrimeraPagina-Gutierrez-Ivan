from django.shortcuts import render
from .forms import AutorForm, LibroForm, EditorialForm, BusquedaAutorForm
from .models import Autor


def inicio(request):
    return render(request, "web/inicio.html")


def crear_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = AutorForm()

    return render(request, "web/crear_autor.html", {"form": form})



def crear_libro(request):
    if request.method == "POST":
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = LibroForm()

    return render(request, "web/crear_libro.html", {"form": form})


def crear_editorial(request):
    if request.method == "POST":
        form = EditorialForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = EditorialForm()

    return render(request, "web/crear_editorial.html", {"form": form})


def buscar_autor(request):
    resultados = None

    if request.method == "POST":
        form = BusquedaAutorForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data["nombre"]
            resultados = Autor.objects.filter(nombre__icontains=nombre)
    else:
        form = BusquedaAutorForm()

    return render(request, "web/buscar.html", {"form": form, "resultados": resultados})
