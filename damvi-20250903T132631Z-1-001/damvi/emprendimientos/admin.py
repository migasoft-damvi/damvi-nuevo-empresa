from django.contrib import admin
from django.contrib.auth.models import User
from .models import CategoriaProducto, IdeaNegocio, Producto, Inversor, Emprendedor, Cliente, Pedido, DetallePedido, Pago, Asesoria, CapitalSemilla, Evento, InscripcionEvento

# Si usas el modelo User por defecto, no es necesario registrarlo aquí
models_to_register = [CategoriaProducto, IdeaNegocio, Producto, Inversor, Emprendedor,
                      Cliente, Pedido, DetallePedido, Pago, Asesoria, CapitalSemilla,
                      Evento, InscripcionEvento]

for m in models_to_register:
    try:
        admin.site.register(m)
    except Exception:
        pass
