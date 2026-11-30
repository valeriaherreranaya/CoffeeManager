from dataclasses import dataclass


@dataclass
class Producto:
    """
    Representa un producto disponible en el
    menú de la cafetería CoffeeManager.
    """

    nombre: str
    precio: int

    def __post_init__(self):
        """Valida los datos del producto."""

        if not self.nombre.strip():
            raise ValueError(
                "El nombre del producto no puede estar vacío."
            )

        if self.precio <= 0:
            raise ValueError(
                "El precio debe ser mayor que cero."
            )