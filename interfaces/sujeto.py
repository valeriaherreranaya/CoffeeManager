from abc import ABC, abstractmethod
from interfaces.observador import Observador


class Sujeto(ABC):
    """Interfaz abstracta que define las operaciones para gestionar y notificar a los observadores."""

    @abstractmethod
    def suscribir(self, observador: Observador):
        """Agrega un observador al sistema."""
        pass

    @abstractmethod
    def desuscribir(self, observador: Observador):
        """Retira un observador del sistema."""
        pass

    @abstractmethod
    def notificar(self, pedido):
        """Notifica a los observadores suscritos."""
        pass