# gestion/management/commands/generate_data.py
# Este archivo define un comando de administración personalizado de Django.
# Su propósito es generar datos de ejemplo para los modelos de la aplicación 'gestion',
# lo cual es útil para pruebas y desarrollo.

from django.core.management.base import BaseCommand
from django.db import connection # Importar connection para resetear secuencias
from gestion.models import Cliente, Vehiculo, Servicio, OrdenReparacion, Mecanico
from datetime import date, timedelta
import random

class Command(BaseCommand):
    """
    Comando de Django para generar datos de ejemplo.
    """
    help = 'Genera 10 entradas de datos de ejemplo para los modelos Cliente, Vehiculo, Servicio, Mecanico y OrdenReparacion.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--mode',
            type=str,
            choices=['reset', 'append'],
            default=None, # Change default to None to trigger interactive prompt
            help='Define el modo de generación de datos: "reset" para eliminar y generar desde 0, "append" para añadir 10 más.'
        )

    def handle(self, *args, **kwargs):
        """
        Lógica principal del comando para generar datos.
        """
        mode = kwargs['mode']

        if mode is None: # If mode is not provided via argument, ask the user
            self.stdout.write(self.style.WARNING('No se especificó el modo de generación de datos.'))
            while True:
                choice = input("¿Desea agregar 10 más (append) o 10 desde 0 (reset)? (append/reset): ").lower()
                if choice in ['append', 'reset']:
                    mode = choice
                    break
                else:
                    self.stdout.write(self.style.ERROR('Opción inválida. Por favor, escriba "append" o "reset".'))

        if mode == 'reset':
            self.stdout.write(self.style.SUCCESS('Eliminando datos existentes...'))
            # Elimina todos los registros existentes de cada modelo para asegurar un estado limpio.
            Cliente.objects.all().delete()
            Vehiculo.objects.all().delete()
            Servicio.objects.all().delete()
            Mecanico.objects.all().delete()
            OrdenReparacion.objects.all().delete()
            self.stdout.write(self.style.SUCCESS('Datos existentes eliminados.'))

            self.stdout.write(self.style.SUCCESS('Reseteando secuencias de IDs...'))
            with connection.cursor() as cursor:
                for model in [Cliente, Vehiculo, Servicio, Mecanico, OrdenReparacion]:
                    table_name = model._meta.db_table
                    cursor.execute(f"UPDATE SQLITE_SEQUENCE SET SEQ=0 WHERE NAME='{table_name}';")
            self.stdout.write(self.style.SUCCESS('Secuencias de IDs reseteadas.'))
        elif mode == 'append':
            self.stdout.write(self.style.SUCCESS('Añadiendo 10 nuevos registros a los datos existentes...'))
        
        # El resto del código de generación de datos se mantiene igual,
        # ya que siempre generará 10 nuevos registros.

        self.stdout.write(self.style.SUCCESS('Generando 10 clientes y 10 vehículos...'))
        clientes = []
        vehiculos = []
        # Bucle para crear 10 clientes y 10 vehículos asociados.
        for i in range(1, 11):
            cliente = Cliente.objects.create(
                nombre=f'Cliente{i}',
                apellido=f'Apellido{i}',
                telefono=f'9{random.randint(10000000, 99999999)}',
                email=f'cliente{i}@example.com' if i % 2 == 0 else None # Email opcional
            )
            clientes.append(cliente)
            # Generar patente única para evitar conflictos en modo 'append'
            unique_patente = f'PAT{random.randint(10000, 99999)}{i:02d}'
            vehiculo = Vehiculo.objects.create(
                patente=unique_patente,
                marca=random.choice(['Toyota', 'Nissan', 'Ford', 'Chevrolet', 'BMW']),
                modelo=random.choice(['Corolla', 'Versa', 'Focus', 'Cruze', 'X5']),
                año=random.randint(2010, 2023),
                cliente=cliente # Asocia el vehículo al cliente creado
            )
            vehiculos.append(vehiculo)
        self.stdout.write(self.style.SUCCESS('10 clientes y 10 vehículos generados.'))

        self.stdout.write(self.style.SUCCESS('Generando 10 servicios...'))
        servicios = []
        nombres_servicios = [
            'Cambio de Aceite', 'Revisión General', 'Cambio de Frenos', 'Alineación',
            'Balanceo', 'Cambio de Neumáticos', 'Diagnóstico Motor', 'Reparación Eléctrica',
            'Cambio de Batería', 'Lavado Detallado'
        ]
        # Precios en pesos chilenos 
        precios_servicios = [35000, 60000, 120000, 45000, 30000, 200000, 80000, 150000, 70000, 40000]

        # Bucle para crear 10 servicios con nombres y precios predefinidos.
        for i in range(10):
            # Generar nombre de servicio único para evitar conflictos en modo 'append'
            unique_service_name = f'{nombres_servicios[i]} {random.randint(1000, 9999)}'
            servicio = Servicio.objects.create(
                nombre=unique_service_name,
                precio=precios_servicios[i]
            )
            servicios.append(servicio)
        self.stdout.write(self.style.SUCCESS('10 servicios generados.'))

        # NUEVA SECCIÓN: Generar 10 mecánicos
        self.stdout.write(self.style.SUCCESS('Generando 10 mecánicos...'))
        mecanicos = []
        especialidades = ['Motor', 'Transmisión', 'Frenos', 'Electricidad', 'Suspensión', 'Carrocería', 'Climatización']
        
        for i in range(1, 11):
            mecanico = Mecanico.objects.create(
                nombre=f'Mecánico{i}',
                apellido=f'Apellido{i}',
                especialidad=random.choice(especialidades),
                activo=random.choice([True, False])
            )
            mecanicos.append(mecanico)
        self.stdout.write(self.style.SUCCESS('10 mecánicos generados.'))

        self.stdout.write(self.style.SUCCESS('Generando 10 órdenes de reparación...'))
        ordenes = []
        estados = ['ingresado', 'en_progreso', 'finalizado']
        # Bucle para crear 10 órdenes de reparación.
        for i in range(10):
            vehiculo_elegido = random.choice(vehiculos) # Selecciona un vehículo al azar
            fecha_ingreso = date(2025, 9, 1) + timedelta(days=i) # Fecha de ingreso incremental
            estado_elegido = random.choice(estados) # Estado aleatorio
            fecha_salida = None
            if estado_elegido == 'finalizado':
                fecha_salida = fecha_ingreso + timedelta(days=random.randint(1, 7)) # Fecha de salida si está finalizado

            # Asignar mecánico aleatorio (puede ser None)
            mecanico_asignado = random.choice(mecanicos + [None])
            
            orden = OrdenReparacion.objects.create(
                vehiculo=vehiculo_elegido,
                fecha_ingreso=fecha_ingreso,
                fecha_salida=fecha_salida,
                estado=estado_elegido,
                mecanico=mecanico_asignado
            )
            servicios_asociados = random.sample(servicios, random.randint(1, 3)) # Asocia 1 a 3 servicios al azar
            orden.servicios.set(servicios_asociados)
            orden.calcular_monto_total() # Calcula el monto total de la orden
            ordenes.append(orden)
        self.stdout.write(self.style.SUCCESS('10 órdenes de reparación generadas.'))

        self.stdout.write(self.style.SUCCESS('Generación de datos de ejemplo completada.'))