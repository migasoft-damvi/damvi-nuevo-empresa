from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import IdeaNegocio, Producto, Inversor, Cliente, Pedido, DetallePedido, Pago, Asesoria, Evento, InscripcionEvento, CategoriaProducto, Emprendedor, CapitalSemilla

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    cedula = forms.CharField(required=False)
    telefono = forms.CharField(required=False)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'cedula', 'telefono', 'password1', 'password2')


class UserLoginForm(AuthenticationForm):
    username = forms.CharField(label='Usuario o correo')


class IdeaNegocioForm(forms.ModelForm):
    class Meta:
        model = IdeaNegocio
        fields = ('nombre', 'descripcion', 'publicado')
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows':4}),
        }


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ('nombre', 'descripcion', 'precio', 'stock', 'categoria')


class InversorForm(forms.ModelForm):
    class Meta:
        model = Inversor
        fields = ('nombre', 'correo', 'telefono', 'monto_disponible')


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ('nombre', 'correo', 'telefono', 'direccion')


class PedidoCreateForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ('cliente',)


class DetallePedidoForm(forms.ModelForm):
    class Meta:
        model = DetallePedido
        fields = ('producto', 'cantidad', 'precio_unitario')


class PagoForm(forms.ModelForm):
    class Meta:
        model = Pago
        fields = ('pedido', 'metodo', 'monto')


class AsesoriaForm(forms.ModelForm):
    class Meta:
        model = Asesoria
        fields = ('idea_negocio', 'titulo', 'descripcion', 'inversores_recomendados', 'recomendaciones_marketing')


class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ('titulo', 'descripcion', 'fecha', 'lugar', 'tipo')


class InscripcionEventoForm(forms.ModelForm):
    class Meta:
        model = InscripcionEvento
        fields = ('evento', )


## El registro de modelos debe ir en admin.py, no aquí


## Si usas DRF, pon los serializers en serializers.py


# ==========================
# Example views (function-based) - place into views.py in your app
# ==========================

"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from .models import Producto, IdeaNegocio
from .forms import ProductoForm, IdeaNegocioForm, UserRegisterForm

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
"""

"""
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('productos/nuevo/', views.producto_create, name='producto_create'),
    path('ideas/nuevo/', views.idea_create, name='idea_create'),
]
"""
