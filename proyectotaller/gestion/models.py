# gestion/models.py
# Este archivo define los modelos de base de datos para la aplicación 'gestion'.
# Cada clase de modelo representa una tabla en la base de datos y define
# los campos y relaciones entre los datos.

from django.db import models

# Modelo Cliente
class Cliente(models.Model):
    """
    Representa a un cliente del taller automotriz.
    Cada cliente tiene un nombre, apellido, teléfono y un email opcional.
    """
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    telefono = models.CharField(max_length=15, verbose_name="Teléfono")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ['apellido', 'nombre']

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

# Modelo Vehiculo
class Vehiculo(models.Model):
    """
    Representa un vehículo propiedad de un cliente.
    Cada vehículo tiene una patente única, marca, modelo, año y está asociado a un cliente.
    """
    patente = models.CharField(max_length=10, unique=True, verbose_name="Patente")
    marca = models.CharField(max_length=50, verbose_name="Marca")
    modelo = models.CharField(max_length=50, verbose_name="Modelo")
    año = models.IntegerField(verbose_name="Año")
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        related_name='vehiculos',
        verbose_name="Cliente"
    )

    class Meta:
        verbose_name = "Vehículo"
        verbose_name_plural = "Vehículos"
        ordering = ['patente']

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.patente})"

# Modelo Servicio
class Servicio(models.Model):
    """
    Representa un servicio ofrecido por el taller.
    Cada servicio tiene un nombre único y un precio.
    """
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre del Servicio")
    precio = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="Precio")

    class Meta:
        verbose_name = "Servicio"
        verbose_name_plural = "Servicios"
        ordering = ['nombre']

    def __str__(self):
        return f"{self.nombre} (${self.precio})"

# Modelo Mecanico
class Mecanico(models.Model):
    """
    Representa a un mecánico del taller.
    Cada mecánico tiene un nombre, apellido, especialidad y estado (activo/inactivo).
    """
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    especialidad = models.CharField(max_length=100, verbose_name="Especialidad")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    class Meta:
        verbose_name = "Mecánico"
        verbose_name_plural = "Mecánicos"
        ordering = ['apellido', 'nombre']

    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.especialidad}"

# Modelo OrdenReparacion
class OrdenReparacion(models.Model):
    """
    Representa una orden de reparación para un vehículo.
    Incluye el vehículo, los servicios asociados, fechas de ingreso y salida,
    estado de la reparación y el monto total.
    """
    ESTADO_CHOICES = [
        ('ingresado', 'Ingresado'),
        ('en_progreso', 'En Progreso'),
        ('finalizado', 'Finalizado'),
    ]

    vehiculo = models.ForeignKey(
        Vehiculo,
        on_delete=models.CASCADE,
        related_name='ordenes_reparacion',
        verbose_name="Vehículo"
    )
    servicios = models.ManyToManyField(
        Servicio,
        related_name='ordenes_reparacion',
        verbose_name="Servicios"
    )
    fecha_ingreso = models.DateField(verbose_name="Fecha de Ingreso")
    fecha_salida = models.DateField(blank=True, null=True, verbose_name="Fecha de Salida")
    estado = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        default='ingresado',
        verbose_name="Estado"
    )
    monto_total = models.DecimalField(
        max_digits=10,
        decimal_places=0,
        default=0,
        verbose_name="Monto Total"
    )
    mecanico = models.ForeignKey(
        Mecanico,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='ordenes_reparacion',
        verbose_name="Mecánico asignado"
    )

    class Meta:
        verbose_name = "Orden de Reparación"
        verbose_name_plural = "Órdenes de Reparación"
        ordering = ['-fecha_ingreso']

    def calcular_monto_total(self):
        total = sum(servicio.precio for servicio in self.servicios.all())
        self.monto_total = total
        self.save()

    def __str__(self):
        return f"Orden N°{self.id} - {self.vehiculo.patente} - {self.estado}"