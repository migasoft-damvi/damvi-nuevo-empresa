from django.db import models
from django.contrib.auth.models import AbstractUser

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
    ESTADOS = [('pendiente','Pendiente'),('enviado','Enviado'),('entregado','Entregado'),('cancelado','Cancelado')]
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
    METODOS = [('tarjeta','Tarjeta'),('efectivo','Efectivo'),('transferencia','Transferencia'),('paypal','PayPal'),('otro','Otro')]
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
    TIPO = [('capacitacion','Capacitación'),('networking','Networking'),('feria','Feria'),('otro','Otro')]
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
        unique_together = ('evento','usuario')
    def _str_(self):
        return f"{self.usuario} inscrito en {self.evento}"