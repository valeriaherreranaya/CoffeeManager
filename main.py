from producto import Producto
from pedido import Pedido
from gestor_pedidos import GestorPedidos
from observadores.barista import Barista
from observadores.caja import Caja
from observadores.seguimiento import Seguimiento


def mostrar_menu():
    """Muestra las opciones principales del sistema."""
    print("\n====================================")
    print("          COFFEE MANAGER")
    print("   Sistema de gestión de pedidos")
    print("====================================")
    print("1. Consultar menú de productos")
    print("2. Registrar pedido")
    print("3. Consultar pedidos registrados")
    print("4. Gestionar suscripciones")
    print("5. Salir")
    print("====================================")


def mostrar_productos(productos):
    """Muestra los productos disponibles en la cafetería."""
    print("\n--- MENÚ DE LA CAFETERÍA ---")

    for i, producto in enumerate(productos, start=1):
        precio = f"{producto.precio:,.0f}".replace(",", ".")
        print(f"{i}. {producto.nombre} - ${precio} COP")

def registrar_pedido(gestor, productos):
    """Solicita los datos y registra un nuevo pedido."""

    origenes = [
        "Mostrador",
        "Mesero",
        "Página web",
        "App móvil"
    ]

    print("\n--- ORIGEN DEL PEDIDO ---")

    for i, origen in enumerate(origenes, start=1):
        print(f"{i}. {origen}")

    try:
        opcion_origen = int(input("Seleccione el origen: "))

        if not 1 <= opcion_origen <= len(origenes):
            print("Origen no válido.")
            return

        mostrar_productos(productos)

        opcion_producto = int(input("Seleccione el producto: "))

        if not 1 <= opcion_producto <= len(productos):
            print("Producto no válido.")
            return

        cantidad = int(input("Ingrese la cantidad: "))

        if cantidad <= 0:
            print("La cantidad debe ser mayor que cero.")
            return

        pedido = Pedido(
            id_pedido=len(gestor.consultar_pedidos()) + 1,
            producto=productos[opcion_producto - 1],
            cantidad=cantidad,
            origen=origenes[opcion_origen - 1]
        )

        gestor.registrar_pedido(pedido)

    except ValueError:
        print("Error: debe ingresar un número entero.")


def consultar_pedidos(gestor):
    """Muestra el historial de pedidos registrados."""

    pedidos = gestor.consultar_pedidos()

    print("\n--- HISTORIAL DE PEDIDOS ---")

    if not pedidos:
        print("No hay pedidos registrados.")
        return

    for pedido in pedidos:
        total = pedido.producto.precio * pedido.cantidad
        total_formateado = f"{total:,.0f}".replace(",", ".")

        print(f"\nPedido #{pedido.id_pedido}")
        print(f"Producto: {pedido.producto.nombre}")
        print(f"Cantidad: {pedido.cantidad}")
        print(f"Origen: {pedido.origen}")
        print(f"Estado: {pedido.estado}")
        print(f"Total: ${total_formateado} COP")
        print("------------------------------------")


def gestionar_suscripciones(gestor, observadores):
    """Permite activar o desactivar los observadores."""

    print("\n--- GESTIÓN DE SUSCRIPCIONES ---")

    for i, (nombre, observador) in enumerate(
        observadores.items(), start=1
    ):
        if observador in gestor.consultar_observadores():
            estado = "Suscrito"
        else:
            estado = "No suscrito"

        print(f"{i}. {nombre} - {estado}")

    print("0. Regresar")

    try:
        opcion = int(input("Seleccione un observador: "))

        if opcion == 0:
            return

        if not 1 <= opcion <= len(observadores):
            print("Opción no válida.")
            return

        nombre = list(observadores.keys())[opcion - 1]
        observador = observadores[nombre]

        if observador in gestor.consultar_observadores():
            gestor.desuscribir(observador)
            print(f"{nombre} se ha desuscrito correctamente.")
        else:
            gestor.suscribir(observador)
            print(f"{nombre} se ha suscrito correctamente.")

    except ValueError:
        print("Error: debe ingresar un número entero.")


def main():
    """Función principal del sistema CoffeeManager."""

    gestor = GestorPedidos()

    productos = [
    Producto("Espresso", 3500),
    Producto("Café americano", 4000),
    Producto("Cappuccino", 5500),
    Producto("Latte", 6000),
    Producto("Mocha", 6500),
    Producto("Croissant", 4500),
    Producto("Cheesecake", 7500)
    ]

    # Creación de los observadores concretos.
    observadores = {
        "Barista": Barista(),
        "Caja": Caja(),
        "Seguimiento": Seguimiento()
    }

    # Suscripción inicial de los observadores.
    for observador in observadores.values():
        gestor.suscribir(observador)

    # Menú interactivo.
    while True:
        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mostrar_productos(productos)

        elif opcion == "2":
            registrar_pedido(gestor, productos)

        elif opcion == "3":
            consultar_pedidos(gestor)

        elif opcion == "4":
            gestionar_suscripciones(gestor, observadores)

        elif opcion == "5":
            print("\n¡Gracias por utilizar CoffeeManager!")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()