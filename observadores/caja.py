from interfaces.observador import Observador


class Caja(Observador):
    """
    Observador encargado de recibir la información
    del pedido y calcular el importe a cobrar.
    """

    def actualizar(self, pedido):
        total = pedido.producto.precio * pedido.cantidad
        total_formateado = f"{total:,.0f}".replace(",", ".")

        print(
            f"[CAJA] Pedido recibido: "
            f"{pedido.cantidad} x {pedido.producto.nombre}. "
            f"Total a cobrar: ${total_formateado} COP."
        )