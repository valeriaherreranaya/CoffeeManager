from interfaces.observador import Observador


class Seguimiento(Observador):
    """
    Observador encargado de informar el estado
    de los pedidos registrados en CoffeeManager.
    """

    def actualizar(self, pedido):
        print(
            f"[SEGUIMIENTO] Pedido #{pedido.id_pedido} | "
            f"Origen: {pedido.origen} | "
            f"Estado: {pedido.estado}."
        )