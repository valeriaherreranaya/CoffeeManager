from dataclasses import dataclass
from producto import Producto


@dataclass
class Pedido:
    """ Representa un pedido realizado por un cliente ed la cafetería CoffeeManager. """

    id_pedido: int
    producto: Producto
    cantidad: int
    origen: str
    estado: str = "Recibido"

    def __post_init__(self):
        """Valida la cantidad del producto solicitado."""
        if self.cantidad <= 0:
            raise ValueError(
                "La cantidad debe ser mayor que cero."
            )