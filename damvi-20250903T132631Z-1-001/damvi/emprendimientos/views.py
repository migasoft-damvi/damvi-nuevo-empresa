from django.shortcuts import render, redirect
from django.contrib.auth import login
from .form import UserRegisterForm, ProductoForm, IdeaNegocioForm
from .models import Producto, IdeaNegocio

## Registro de usuario
def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form})

## Crear producto
def producto_create(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save(commit=False)
            producto.id_usuario = request.user
            producto.save()
            return redirect('producto_detail', producto.id)
    else:
        form = ProductoForm()
    return render(request, 'producto_form.html', {'form': form})

## Crear idea de negocio
def idea_create(request):
    if request.method == 'POST':
        form = IdeaNegocioForm(request.POST)
        if form.is_valid():
            idea = form.save(commit=False)
            idea.id_usuario = request.user
            idea.save()
            return redirect('idea_detail', idea.id)
    else:
        form = IdeaNegocioForm()
    return render(request, 'idea_form.html', {'form': form})

# Vista para la página principal
def home(request):
    return render(request, 'home.html')