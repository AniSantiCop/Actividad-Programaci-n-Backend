# gestion/tests.py
# Este archivo contiene las pruebas unitarias para la aplicación 'gestion'.
# Aquí se pueden escribir pruebas para los modelos, vistas, formularios, etc.,
# para asegurar que el código funciona como se espera.

from django.test import TestCase
from .models import Cliente, Vehiculo, Servicio, OrdenReparacion, Mecanico
from datetime import date, timedelta

class ClienteModelTest(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nombre="Juan",
            apellido="Perez",
            telefono="123456789",
            email="juan.perez@example.com"
        )

    def test_creacion_cliente(self):
        self.assertEqual(self.cliente.nombre, "Juan")
        self.assertEqual(self.cliente.apellido, "Perez")
        self.assertEqual(self.cliente.telefono, "123456789")
        self.assertEqual(self.cliente.email, "juan.perez@example.com")
        self.assertTrue(isinstance(self.cliente, Cliente))

    def test_lectura_cliente(self):
        cliente_recuperado = Cliente.objects.get(id=self.cliente.id)
        self.assertEqual(cliente_recuperado.nombre, "Juan")

    def test_actualizacion_cliente(self):
        self.cliente.nombre = "Pedro"
        self.cliente.save()
        cliente_actualizado = Cliente.objects.get(id=self.cliente.id)
        self.assertEqual(cliente_actualizado.nombre, "Pedro")

    def test_eliminacion_cliente(self):
        cliente_id = self.cliente.id
        self.cliente.delete()
        with self.assertRaises(Cliente.DoesNotExist):
            Cliente.objects.get(id=cliente_id)

class VehiculoModelTest(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nombre="Ana",
            apellido="Gomez",
            telefono="987654321",
            email="ana.gomez@example.com"
        )
        self.vehiculo = Vehiculo.objects.create(
            patente="XYZ789",
            marca="Honda",
            modelo="Civic",
            año=2022,
            cliente=self.cliente
        )

    def test_creacion_vehiculo(self):
        self.assertEqual(self.vehiculo.patente, "XYZ789")
        self.assertEqual(self.vehiculo.marca, "Honda")
        self.assertEqual(self.vehiculo.modelo, "Civic")
        self.assertEqual(self.vehiculo.año, 2022)
        self.assertEqual(self.vehiculo.cliente, self.cliente)
        self.assertTrue(isinstance(self.vehiculo, Vehiculo))

    def test_relacion_cliente_vehiculo(self):
        self.assertEqual(self.cliente.vehiculos.count(), 1)
        self.assertEqual(self.cliente.vehiculos.first(), self.vehiculo)

class ServicioModelTest(TestCase):
    def setUp(self):
        self.servicio = Servicio.objects.create(
            nombre="Cambio de Aceite",
            precio=50.00
        )

    def test_creacion_servicio(self):
        self.assertEqual(self.servicio.nombre, "Cambio de Aceite")
        self.assertEqual(self.servicio.precio, 50.00)
        self.assertTrue(isinstance(self.servicio, Servicio))

class MecanicoModelTest(TestCase):
    def setUp(self):
        self.mecanico = Mecanico.objects.create(
            nombre="Carlos",
            apellido="Lopez",
            especialidad="Motor",
            activo=True
        )

    def test_creacion_mecanico(self):
        self.assertEqual(self.mecanico.nombre, "Carlos")
        self.assertEqual(self.mecanico.apellido, "Lopez")
        self.assertEqual(self.mecanico.especialidad, "Motor")
        self.assertEqual(self.mecanico.activo, True)
        self.assertTrue(isinstance(self.mecanico, Mecanico))

    def test_lectura_mecanico(self):
        mecanico_recuperado = Mecanico.objects.get(id=self.mecanico.id)
        self.assertEqual(mecanico_recuperado.nombre, "Carlos")

    def test_actualizacion_mecanico(self):
        self.mecanico.especialidad = "Frenos"
        self.mecanico.save()
        mecanico_actualizado = Mecanico.objects.get(id=self.mecanico.id)
        self.assertEqual(mecanico_actualizado.especialidad, "Frenos")

    def test_eliminacion_mecanico(self):
        mecanico_id = self.mecanico.id
        self.mecanico.delete()
        with self.assertRaises(Mecanico.DoesNotExist):
            Mecanico.objects.get(id=mecanico_id)

    def test_representacion_string_mecanico(self):
        self.assertEqual(str(self.mecanico), "Carlos Lopez - Motor")

class OrdenReparacionModelTest(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nombre="Roberto",
            apellido="Diaz",
            telefono="112233445",
            email="roberto.diaz@example.com"
        )
        self.vehiculo = Vehiculo.objects.create(
            patente="ABC123",
            marca="Toyota",
            modelo="Corolla",
            año=2020,
            cliente=self.cliente
        )
        self.mecanico = Mecanico.objects.create(
            nombre="Miguel",
            apellido="Torres",
            especialidad="Electricidad",
            activo=True
        )
        self.servicio1 = Servicio.objects.create(
            nombre="Cambio de Frenos",
            precio=150.00
        )
        self.servicio2 = Servicio.objects.create(
            nombre="Revisión General",
            precio=100.00
        )
        self.orden = OrdenReparacion.objects.create(
            vehiculo=self.vehiculo,
            fecha_ingreso=date.today(),
            estado="ingresado",
            mecanico=self.mecanico
        )
        self.orden.servicios.add(self.servicio1)
        self.orden.servicios.add(self.servicio2)
        self.orden.calcular_monto_total()

    def test_creacion_orden_reparacion(self):
        self.assertEqual(self.orden.vehiculo, self.vehiculo)
        self.assertEqual(self.orden.mecanico, self.mecanico)
        self.assertEqual(self.orden.estado, "ingresado")
        self.assertEqual(self.orden.servicios.count(), 2)
        self.assertTrue(isinstance(self.orden, OrdenReparacion))

    def test_calculo_monto_total(self):
        expected_total = self.servicio1.precio + self.servicio2.precio
        self.assertEqual(self.orden.monto_total, expected_total)

    def test_actualizacion_estado_orden(self):
        self.orden.estado = "finalizado"
        self.orden.fecha_salida = date.today() + timedelta(days=5)
        self.orden.save()
        orden_actualizada = OrdenReparacion.objects.get(id=self.orden.id)
        self.assertEqual(orden_actualizada.estado, "finalizado")
        self.assertIsNotNone(orden_actualizada.fecha_salida)

    def test_eliminacion_orden(self):
        orden_id = self.orden.id
        self.orden.delete()
        with self.assertRaises(OrdenReparacion.DoesNotExist):
            OrdenReparacion.objects.get(id=orden_id)

    def test_relacion_orden_mecanico(self):
        self.assertEqual(self.mecanico.ordenes_reparacion.count(), 1)
        self.assertEqual(self.mecanico.ordenes_reparacion.first(), self.orden)

    def test_orden_sin_mecanico(self):
        orden_sin_mecanico = OrdenReparacion.objects.create(
            vehiculo=self.vehiculo,
            fecha_ingreso=date.today(),
            estado="ingresado",
            mecanico=None
        )
        self.assertIsNone(orden_sin_mecanico.mecanico)
        orden_recuperada = OrdenReparacion.objects.get(id=orden_sin_mecanico.id)
        self.assertIsNone(orden_recuperada.mecanico)