"""Servicio principal para administrar productos y clientes."""


class Restaurante:
    """Gestiona los registros básicos del restaurante."""

    def __init__(self, nombre):
        self.nombre = nombre
        self._productos = []
        self._clientes = []

    def agregar_producto(self, producto):
        """Agrega un producto al menú disponible."""
        self._productos.append(producto)

    def registrar_cliente(self, cliente):
        """Registra un cliente en el sistema."""
        self._clientes.append(cliente)

    def listar_productos(self):
        """Muestra todos los productos registrados."""
        print("\nMENÚ DEL RESTAURANTE")
        print("--------------------")
        if not self._productos:
            print("No hay productos registrados.")
            return

        for numero, producto in enumerate(self._productos, start=1):
            print(f"{numero}. {producto}")

    def listar_clientes(self):
        """Muestra todos los clientes registrados."""
        print("\nCLIENTES REGISTRADOS")
        print("--------------------")
        if not self._clientes:
            print("No hay clientes registrados.")
            return

        for numero, cliente in enumerate(self._clientes, start=1):
            print(f"{numero}. {cliente}")

    def __str__(self):
        return f"Restaurante {self.nombre}"
