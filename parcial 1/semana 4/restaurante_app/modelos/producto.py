"""Modelo que representa un producto del menú del restaurante."""


class Producto:
    """Guarda la información básica de un plato o bebida."""

    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostrar_informacion(self):
        """Muestra la información del producto."""
        print(f"Producto: {self.nombre}")
        print(f"Categoría: {self.categoria}")
        print(f"Precio: ${self.precio:.2f}")

    def __str__(self):
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"
