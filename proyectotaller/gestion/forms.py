# gestion/forms.py
# Este archivo define los formularios de Django para los modelos de la aplicación 'gestion'.
# Estos formularios se utilizan para crear y actualizar instancias de los modelos
# a través de la interfaz web, proporcionando validación y renderizado de campos.

from django import forms
from .models import Cliente, Vehiculo, Servicio, OrdenReparacion, Mecanico

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nombre', 'apellido', 'telefono', 'email']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

class VehiculoForm(forms.ModelForm):
    class Meta:
        model = Vehiculo
        fields = ['patente', 'marca', 'modelo', 'año', 'cliente']
        widgets = {
            'patente': forms.TextInput(attrs={'class': 'form-control'}),
            'marca': forms.TextInput(attrs={'class': 'form-control'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control'}),
            'año': forms.NumberInput(attrs={'class': 'form-control'}),
            'cliente': forms.Select(attrs={'class': 'form-control'}),
        }

class ServicioForm(forms.ModelForm):
    class Meta:
        model = Servicio
        fields = ['nombre', 'precio']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control', 'step': '1'}),
        }

class MecanicoForm(forms.ModelForm):
    class Meta:
        model = Mecanico
        fields = ['nombre', 'apellido', 'especialidad', 'activo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'especialidad': forms.TextInput(attrs={'class': 'form-control'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class OrdenReparacionForm(forms.ModelForm):
    class Meta:
        model = OrdenReparacion
        fields = ['vehiculo', 'servicios', 'fecha_ingreso', 'fecha_salida', 'estado', 'mecanico']
        widgets = {
            'vehiculo': forms.Select(attrs={'class': 'form-control'}),
            'servicios': forms.SelectMultiple(attrs={'class': 'form-control'}),
            'fecha_ingreso': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'fecha_salida': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'mecanico': forms.Select(attrs={'class': 'form-control'}),
        }