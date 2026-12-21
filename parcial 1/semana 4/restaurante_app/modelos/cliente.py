"""Modelo que representa a una persona que consume en el restaurante."""


class Cliente:
    """Almacena los datos de identificación de un cliente."""

    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

    def mostrar_informacion(self):
        """Muestra los datos del cliente."""
        print(f"Cliente: {self.nombre}")
        print(f"Teléfono: {self.telefono}")

    def __str__(self):
        return f"{self.nombre} - Teléfono: {self.telefono}"
