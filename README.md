# ☕ CoffeeManager

Sistema de gestión de pedidos de una cafetería desarrollado en Python mediante el patrón de comportamiento **Observer (Observador)**.

## 📚 Información académica

- **Universidad:** Universidad Internacional de La Rioja (UNIR).
- **Carrera:** Ingeniería Informática.
- **Asignatura:** Reutilización de Software.
- **Actividad:** Laboratorio - Patrones de comportamiento.
- **Estudiante:** Valeria Herrera Anaya.

## 📖 Descripción del proyecto

CoffeeManager es una aplicación de consola que permite gestionar los pedidos de una cafetería y notificar automáticamente a las diferentes áreas involucradas en el proceso.

El sistema implementa el patrón de diseño Observer para establecer una comunicación entre el gestor de pedidos y los observadores suscritos, favoreciendo el bajo acoplamiento, la modularidad y la reutilización del software.

## 🎯 Objetivos

- Implementar el patrón de comportamiento Observer.
- Aplicar los principios de programación orientada a objetos.
- Reducir el acoplamiento entre los componentes del sistema.
- Facilitar la incorporación de nuevos observadores.
- Verificar el funcionamiento mediante pruebas unitarias.

## ⚙️ Funcionalidades

- Consultar el menú de productos.
- Registrar nuevos pedidos.
- Seleccionar el origen de los pedidos.
- Notificar automáticamente a los observadores suscritos.
- Consultar el historial de pedidos.
- Gestionar las suscripciones de los observadores.
- Validar los datos ingresados por el usuario.

### Orígenes de los pedidos

1. Mostrador.
2. Mesero.
3. Página web.
4. App móvil.

### Observadores

| Observador | Responsabilidad |
|---|---|
| Barista | Recibir la información del producto que debe preparar. |
| Caja | Calcular y comunicar el importe del pedido. |
| Seguimiento | Informar el identificador, origen y estado del pedido. |

## 🧩 Patrón de diseño Observer

El patrón Observer establece una relación de uno a muchos entre objetos, permitiendo que los observadores suscritos reciban notificaciones cuando ocurre un evento en el sujeto observable.

En CoffeeManager se implementa mediante los siguientes componentes:

- **Sujeto:** clase abstracta que define las operaciones de suscripción, cancelación y notificación.
- **Observador:** clase abstracta que establece el método de actualización.
- **GestorPedidos:** sujeto observable concreto.
- **Barista, Caja y Seguimiento:** observadores concretos.
- **Pedido y Producto:** modelos de datos del sistema.

## 📁 Estructura del proyecto

```text
CoffeeManager/
├── interfaces/
│   ├── __init__.py
│   ├── observador.py
│   └── sujeto.py
├── observadores/
│   ├── __init__.py
│   ├── barista.py
│   ├── caja.py
│   └── seguimiento.py
├── tests/
│   ├── __init__.py
│   └── test_pedidos.py
├── docs/
│   └── diagrama_uml.png
├── gestor_pedidos.py
├── main.py
├── pedido.py
├── producto.py
├── .gitignore
└── README.md
```

## 💻 Tecnologías utilizadas

- Python 3.
- Visual Studio Code.
- Git.
- GitHub.
- Programación orientada a objetos.
- Módulos nativos: abc, dataclasses y unittest.

## 🚀 Instrucciones de ejecución

### Requisitos previos

- Python 3.7 o superior.
- Git (opcional).
- Visual Studio Code o cualquier editor de código.

No es necesario instalar dependencias externas.

### Ejecutar el programa

Abrir una terminal dentro de la carpeta CoffeeManager y ejecutar:

```bash
python main.py
```

### Menú principal

```text
====================================
          COFFEE MANAGER
   Sistema de gestión de pedidos
====================================
1. Consultar menú de productos
2. Registrar pedido
3. Consultar pedidos registrados
4. Gestionar suscripciones
5. Salir
====================================
```

## ☕ Ejemplo de funcionamiento

Un cliente realiza un pedido de dos cappuccinos desde el mostrador.

El sistema registra el pedido y notifica automáticamente a los observadores suscritos.

```text
Pedido #1 registrado correctamente.

[BARISTA] Preparar 2 x Cappuccino.
[CAJA] Pedido recibido: 2 x Cappuccino. Total a cobrar: $110.00 MXN.
[SEGUIMIENTO] Pedido #1 | Origen: Mostrador | Estado: Recibido.
```

## 🧪 Pruebas unitarias

El proyecto incluye pruebas unitarias desarrolladas mediante unittest y unittest.mock.

| ID | Prueba |
|---|---|
| CP01 | Cálculo del importe del pedido. |
| CP02 | Validación del estado inicial. |
| CP03 | Notificación de los observadores suscritos. |
| CP04 | Cancelación de suscripciones. |
| CP05 | Prevención de suscripciones duplicadas. |

Para ejecutar las pruebas:

```bash
python -m unittest discover -s tests -v
```

## 📐 Diagrama UML

El diagrama de clases representa la estructura del sistema, sus componentes y las relaciones establecidas mediante el patrón Observer.

![Diagrama UML de CoffeeManager](docs/diagrama_uml.png)

## ✅ Ventajas de la implementación

- Bajo acoplamiento.
- Modularidad.
- Reutilización de software.
- Suscripciones dinámicas.
- Facilidad de mantenimiento.
- Aplicación del polimorfismo.
- Principio abierto/cerrado (OCP).
- Principio de responsabilidad única (SRP).

## ⚠️ Limitaciones

- Los pedidos se almacenan temporalmente en memoria.
- Las notificaciones se realizan de manera síncrona.
- Cada pedido admite un tipo de producto y varias unidades.
- Los precios son ficticios y están expresados en pesos mexicanos.
- Los canales de entrada y las notificaciones son simulados.
- No se realizan transacciones monetarias reales.
- El estado inicial del pedido es Recibido.

## 📚 Referencias

- Gamma, E., Helm, R., Johnson, R. y Vlissides, J. (1994). Design Patterns: Elements of Reusable Object-Oriented Software. Addison-Wesley.
- [Refactoring.Guru - Observer](https://refactoring.guru/es/design-patterns/observer).
- [Documentación oficial de Python - ABC](https://docs.python.org/es/3/library/abc.html).
- [Documentación oficial de Python - Dataclasses](https://docs.python.org/es/3/library/dataclasses.html).
- [Documentación oficial de Python - Unittest](https://docs.python.org/es/3/library/unittest.html).

## 🎓 Finalidad académica

Este proyecto fue desarrollado con fines educativos para la asignatura Reutilización de Software de la Universidad Internacional de La Rioja (UNIR).

---

Desarrollado con Python y mucho café. ☕
