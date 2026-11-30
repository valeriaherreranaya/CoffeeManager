from abc import ABC, abstractmethod


class Observador(ABC):
    """Interfaz abstracta que define el comportamiento de los observadores del sistema CoffeeManager."""

    @abstractmethod
    def actualizar(self, pedido):
        """ Recibe una notificación cuando se registra o actualiza un pedido en la cafetería."""
        pass