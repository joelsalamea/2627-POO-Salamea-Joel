"""
Programa de gestión de mascotas utilizando programación tradicional.
Este programa utiliza variables y funciones; no define clases ni objetos.
"""


def registrar_mascota():
    """Solicita por teclado los datos básicos de una mascota."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida con números enteros.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra la información registrada de la mascota."""
    print("\nInformación de la mascota")
    print("------------------------")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


def main():
    print("Gestión de mascotas - Programación tradicional")
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()
