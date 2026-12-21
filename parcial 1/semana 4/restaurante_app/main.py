"""Punto de entrada del sistema modular de gestión de restaurante."""

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    """Crea objetos y demuestra el funcionamiento del servicio."""
    restaurante = Restaurante("The View Restaurant")

    # Se crean objetos de las clases ubicadas en la carpeta modelos.
    producto1 = Producto("Seco de pollo", "Plato fuerte", 7.50)
    producto2 = Producto("Jugo de mora", "Bebida", 2.25)

    cliente1 = Cliente("Ana Pérez", "0991112233")
    cliente2 = Cliente("Carlos Mora", "0987654321")

    # El restaurante administra los objetos agregados desde main.py.
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    print(restaurante)
    restaurante.listar_productos()
    restaurante.listar_clientes()


if __name__ == "__main__":
    main()
