# gestion/admin.py
# Este archivo se utiliza para registrar los modelos de la aplicación 'gestion'
# en la interfaz de administración de Django. Esto permite a los administradores
# gestionar los datos de estos modelos a través de una interfaz web.

from django.contrib import admin
from .models import Cliente, Vehiculo, Servicio, OrdenReparacion, Mecanico

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'apellido', 'telefono', 'email']
    search_fields = ['nombre', 'apellido', 'telefono', 'email']
    list_filter = ['nombre', 'apellido']
    ordering = ['apellido', 'nombre']

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ['patente', 'marca', 'modelo', 'año', 'cliente']
    search_fields = ['patente', 'marca', 'modelo', 'cliente__nombre', 'cliente__apellido']
    list_filter = ['marca', 'modelo', 'año']
    ordering = ['patente']

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio']
    search_fields = ['nombre']
    list_filter = ['precio']
    ordering = ['nombre']

@admin.register(Mecanico)
class MecanicoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'apellido', 'especialidad', 'activo']
    search_fields = ['nombre', 'apellido', 'especialidad']
    list_filter = ['especialidad', 'activo']
    ordering = ['apellido', 'nombre']

@admin.register(OrdenReparacion)
class OrdenReparacionAdmin(admin.ModelAdmin):
    list_display = ['id', 'vehiculo', 'fecha_ingreso', 'fecha_salida', 'estado', 'monto_total', 'mecanico']
    search_fields = ['vehiculo__patente', 'vehiculo__marca', 'vehiculo__modelo']
    list_filter = ['estado', 'fecha_ingreso', 'mecanico']
    ordering = ['-fecha_ingreso']
    filter_horizontal = ['servicios']
    
    fieldsets = [
        ('Información Principal', {
            'fields': ['vehiculo', 'mecanico', 'estado']
        }),
        ('Fechas', {
            'fields': ['fecha_ingreso', 'fecha_salida']
        }),
        ('Servicios y Monto', {
            'fields': ['servicios', 'monto_total']
        }),
    ]
    
    readonly_fields = ['monto_total']