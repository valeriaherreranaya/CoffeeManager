from interfaces.sujeto import Sujeto
from interfaces.observador import Observador


class GestorPedidos(Sujeto):
    """
    Sujeto observable encargado de gestionar los pedidos
    y notificar a los observadores suscritos.
    """

    def __init__(self):
        self._observadores = []
        self._pedidos = []

    def suscribir(self, observador: Observador):
        """Agrega un observador si no está suscrito."""
        if observador not in self._observadores:
            self._observadores.append(observador)

    def desuscribir(self, observador: Observador):
        """Retira un observador del sistema."""
        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar(self, pedido):
        """Notifica a todos los observadores suscritos."""
        for observador in self._observadores.copy():
            observador.actualizar(pedido)

    def registrar_pedido(self, pedido):
        """Registra un nuevo pedido y notifica a los observadores."""
        self._pedidos.append(pedido)

        print(f"\nPedido #{pedido.id_pedido} registrado correctamente.")

        self.notificar(pedido)

    def consultar_pedidos(self):
        """Devuelve los pedidos registrados."""
        return self._pedidos.copy()

    def consultar_observadores(self):
        """Devuelve los observadores suscritos."""
        return self._observadores.copy()