from interfaces.observador import Observador


class Barista(Observador):
    """ Observador encargado de recibir los pedidos que deben prepararse en la cafetería."""

    def actualizar(self, pedido):
        print(
            f"[BARISTA] Preparar {pedido.cantidad} "
            f"x {pedido.producto.nombre}."
        )