# Tarea Semana 4

## Organización modular de un proyecto Python con POO

**Estudiante:** Joel Salamea

## Descripción del sistema

Este proyecto implementa un sistema básico de gestión de restaurante. Permite representar productos del menú y clientes, además de administrar ambos registros mediante un servicio principal.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
```

- `Producto`: representa platos o bebidas disponibles.
- `Cliente`: representa una persona registrada en el restaurante.
- `Restaurante`: administra los productos y clientes.
- `main.py`: crea los objetos y demuestra el funcionamiento del sistema.

## Ejecución

Desde la raíz del repositorio:

```bash
cd "parcial 1/semana 4/restaurante_app"
python main.py
```

## Reflexión

La modularización permite separar responsabilidades y organizar mejor el código. Las clases de modelos representan datos, el servicio contiene las operaciones y `main.py` coordina el funcionamiento, lo que facilita comprender, mantener y ampliar el proyecto.
