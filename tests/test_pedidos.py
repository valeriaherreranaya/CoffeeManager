import unittest
from unittest.mock import Mock

from producto import Producto
from pedido import Pedido
from gestor_pedidos import GestorPedidos
from observadores.barista import Barista
from observadores.caja import Caja
from observadores.seguimiento import Seguimiento


class TestPedidos(unittest.TestCase):

    def setUp(self):
        """Prepara los elementos necesarios para cada prueba."""
        self.gestor = GestorPedidos()
        self.producto = Producto("Cappuccino", 5500)

        self.pedido = Pedido(
            id_pedido=1,
            producto=self.producto,
            cantidad=2,
            origen="Mostrador"
        )

        self.barista = Mock(spec=Barista)
        self.caja = Mock(spec=Caja)
        self.seguimiento = Mock(spec=Seguimiento)

    def test_calculo_total(self):
        """Comprueba el importe total del pedido."""
        total = self.pedido.producto.precio * self.pedido.cantidad
        self.assertEqual(total, 11000)

    def test_estado_inicial(self):
        """Comprueba el estado inicial del pedido."""
        self.assertEqual(self.pedido.estado, "Recibido")

    def test_notificacion_observadores(self):
        """Comprueba que todos los observadores sean notificados."""
        self.gestor.suscribir(self.barista)
        self.gestor.suscribir(self.caja)
        self.gestor.suscribir(self.seguimiento)

        self.gestor.registrar_pedido(self.pedido)

        self.barista.actualizar.assert_called_once_with(self.pedido)
        self.caja.actualizar.assert_called_once_with(self.pedido)
        self.seguimiento.actualizar.assert_called_once_with(self.pedido)

    def test_desuscribir_observador(self):
        """Comprueba que un observador retirado no reciba noticias."""
        self.gestor.suscribir(self.barista)
        self.gestor.suscribir(self.caja)

        self.gestor.desuscribir(self.caja)
        self.gestor.registrar_pedido(self.pedido)

        self.barista.actualizar.assert_called_once_with(self.pedido)
        self.caja.actualizar.assert_not_called()

    def test_suscripcion_duplicada(self):
        """Comprueba que no se generen notificaciones duplicadas."""
        self.gestor.suscribir(self.barista)
        self.gestor.suscribir(self.barista)

        self.gestor.registrar_pedido(self.pedido)

        self.barista.actualizar.assert_called_once_with(self.pedido)


if __name__ == "__main__":
    unittest.main()