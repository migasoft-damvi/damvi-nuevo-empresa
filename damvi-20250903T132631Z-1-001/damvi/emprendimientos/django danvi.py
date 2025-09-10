# Django app: models, forms, admin, serializers and example views/urls
# File: django_app/models_forms_admin.py
# This single file contains:
# - models.py content
# - forms.py content
# - admin.py registrations
# - simple serializers and example views/snippets for reference

# ==========================
# models.py
# ==========================
from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom user to store cedula and telefono
class User(AbstractUser):
    cedula = models.CharField(max_length=20, unique=True, null=True, blank=True)
    telefono = models.CharField(max_length=20, null=True, blank=True)

    def _str_(self):
        return f"{self.get_full_name() or self.username} ({self.email})"


class CategoriaProducto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def _str_(self):
        return self.nombre


class IdeaNegocio(models.Model):
    id_usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ideas')
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    fecha = models.DateField(auto_now_add=True)
    publicado = models.BooleanField(default=False)

    def _str_(self):
        return f"{self.nombre} - {self.id_usuario}"


class Producto(models.Model):
    id_usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='productos')
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    categoria = models.ForeignKey(CategoriaProducto, on_delete=models.SET_NULL, null=True, blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.nombre} - {self.id_usuario}"


class Inversor(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    monto_disponible = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def _str_(self):
        return self.nombre


class Emprendedor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil_emprendedor')
    bio = models.TextField(blank=True)
    direccion = models.CharField(max_length=200, blank=True)

    def _str_(self):
        return self.user.get_full_name() or self.user.username


class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    direccion = models.CharField(max_length=200, blank=True)

    def _str_(self):
        return self.nombre


class Pedido(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('enviado', 'Enviado'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
    ]
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='pedidos')
    fecha = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def _str_(self):
        return f"Pedido #{self.id} - {self.cliente.nombre} - {self.estado}"


class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, related_name='detalles_pedido')
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)

    def subtotal(self):
        return self.cantidad * self.precio_unitario

    def _str_(self):
        return f"{self.cantidad} x {self.producto.nombre} (Pedido {self.pedido.id})"


class Pago(models.Model):
    METODOS = [
        ('tarjeta', 'Tarjeta'),
        ('efectivo', 'Efectivo'),
        ('transferencia', 'Transferencia'),
        ('paypal', 'PayPal'),
        ('otro', 'Otro'),
    ]
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='pagos')
    metodo = models.CharField(max_length=20, choices=METODOS)
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"Pago {self.id} - {self.monto} ({self.metodo})"


class Asesoria(models.Model):
    id_usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='asesorias')
    idea_negocio = models.ForeignKey(IdeaNegocio, on_delete=models.CASCADE, related_name='asesorias')
    titulo = models.CharField(max_length=150, default='Asesoría')
    descripcion = models.TextField(blank=True)
    inversores_recomendados = models.TextField(blank=True)
    recomendaciones_marketing = models.TextField(blank=True)
    fecha = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"Asesoria {self.id} - {self.titulo}"


class CapitalSemilla(models.Model):
    id_usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='capitals')
    inversor = models.ForeignKey(Inversor, on_delete=models.SET_NULL, null=True, blank=True, related_name='inversiones')
    idea_negocio = models.ForeignKey(IdeaNegocio, on_delete=models.CASCADE, related_name='capitales')
    producto_related = models.ForeignKey(Producto, on_delete=models.SET_NULL, null=True, blank=True, related_name='capitales')
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"Capital #{self.id} - {self.monto}"


class Evento(models.Model):
    TIPO = [
        ('capacitacion', 'Capacitación'),
        ('networking', 'Networking'),
        ('feria', 'Feria'),
        ('otro', 'Otro'),
    ]
    titulo = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    fecha = models.DateField()
    lugar = models.CharField(max_length=150, blank=True)
    tipo = models.CharField(max_length=20, choices=TIPO)

    def _str_(self):
        return self.titulo


class InscripcionEvento(models.Model):
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='inscripciones')
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inscripciones_eventos')
    fecha_inscripcion = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('evento', 'usuario')

    def _str_(self):
        return f"{self.usuario} inscrito en {self.evento}"


# ==========================
# forms.py
# ==========================
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

# Model imports (assuming same file for demo; in a real app import from .models)
# from .models import User, IdeaNegocio, Producto, Inversor, Cliente, Pedido, DetallePedido, Pago, Asesoria, Evento, InscripcionEvento, CategoriaProducto, Emprendedor, CapitalSemilla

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


# ==========================
# admin.py
# ==========================
from django.contrib import admin

# Register models in the admin
models_to_register = [User, CategoriaProducto, IdeaNegocio, Producto, Inversor, Emprendedor,
                      Cliente, Pedido, DetallePedido, Pago, Asesoria, CapitalSemilla,
                      Evento, InscripcionEvento]

for m in models_to_register:
    try:
        admin.site.register(m)
    except Exception:
        # if already registered (e.g., User may be replaced by custom user in AUTH_USER_MODEL)
        pass


# ==========================
# serializers.py (optional) - small example using Django REST Framework style
# ==========================
try:
    from rest_framework import serializers

    class ProductoSerializer(serializers.ModelSerializer):
        class Meta:
            model = Producto
            fields = '_all_'

    class IdeaNegocioSerializer(serializers.ModelSerializer):
        class Meta:
            model = IdeaNegocio
            fields = '_all_'

except Exception:
    # DRF not installed, serializers skipped
    pass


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

# ==========================
# Example urls.py snippets
# ==========================
"""
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('productos/nuevo/', views.producto_create, name='producto_create'),
    path('ideas/nuevo/', views.idea_create, name='idea_create'),
]
"""

# ==========================
# Notes & recomendaciones:
# 1) Añade en settings.py: AUTH_USER_MODEL = 'yourapp.User'
# 2) Separa este monolito en archivos: models.py, forms.py, admin.py, views.py, serializers.py, urls.py.
# 3) Aplica migraciones: python manage.py makemigrations && python manage.py migrate
# 4) Considera permisos y roles (Group/Permissions) para admin / emprendedor / inversor / cliente.
# 5) Para APIs, instala Django REST Framework.

# Fin del archivo