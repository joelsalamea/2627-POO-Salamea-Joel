"""
Tarea Semana 2 - Técnicas de programación
Ejemplo de una clase que representa un libro del mundo real.
"""


class Libro:
    """Representa un libro con información básica y estado de préstamo."""

    def __init__(self, titulo, autor, numero_paginas):
        self.titulo = titulo
        self.autor = autor
        self.numero_paginas = numero_paginas
        self.prestado = False

    def prestar(self):
        """Marca el libro como prestado si está disponible."""
        if self.prestado:
            print(f'El libro "{self.titulo}" ya se encuentra prestado.')
        else:
            self.prestado = True
            print(f'Se prestó el libro "{self.titulo}".')

    def devolver(self):
        """Marca el libro como disponible cuando se devuelve."""
        if self.prestado:
            self.prestado = False
            print(f'Se devolvió el libro "{self.titulo}".')
        else:
            print(f'El libro "{self.titulo}" ya está disponible.')

    def mostrar_informacion(self):
        """Muestra los datos del libro y su estado actual."""
        estado = "Prestado" if self.prestado else "Disponible"
        print("-" * 35)
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Número de páginas: {self.numero_paginas}")
        print(f"Estado: {estado}")


def main():
    """Crea y utiliza dos objetos diferentes de la clase Libro."""
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
    libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 96)

    print("Información de los libros:")
    libro1.mostrar_informacion()
    libro2.mostrar_informacion()

    print("\nOperaciones con los libros:")
    libro1.prestar()
    libro1.mostrar_informacion()

    libro2.devolver()
    libro2.prestar()
    libro2.devolver()
    libro2.mostrar_informacion()


if __name__ == "__main__":
    main()
