"""
Programa principal que crea y utiliza objetos de la clase Mascota.
"""

from mascota import Mascota


def main():
    print("Gestión de mascotas - Programación orientada a objetos")

    mascota1 = Mascota("Luna", "Perro", 4)
    mascota2 = Mascota("Milo", "Gato", 2)

    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


if __name__ == "__main__":
    main()
