"""
Clase Mascota utilizada en el programa con programación orientada a objetos.
"""


class Mascota:
    """Representa una mascota con nombre, especie y edad."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos básicos de la mascota."""
        print("\nInformación de la mascota")
        print("------------------------")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        """Muestra un sonido aproximado según la especie."""
        especie = self.especie.lower()

        if especie == "perro":
            sonido = "¡Guau!"
        elif especie == "gato":
            sonido = "¡Miau!"
        elif especie == "ave" or especie == "pájaro" or especie == "pajaro":
            sonido = "¡Pío!"
        else:
            sonido = "Esta mascota hace un sonido propio."

        print(f"{self.nombre} dice: {sonido}")
