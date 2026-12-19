# Sistema básico de restaurante (POO en Python)

**Autor:** Chaquinga Gutierrez Aracely Valeria  
**Materia:** Programación Orientada a Objetos - Semana 4

## Descripción
Proyecto sencillo en Python que modela parte de un restaurante (productos, clientes y administración básica) usando clases, objetos, constructores, `__str__` e importaciones entre módulos, sin menú interactivo ni base de datos.

## Estructura del proyecto
- `modelos/producto.py`: define la clase `Producto` con los datos básicos de un plato o bebida.
- `modelos/cliente.py`: define la clase `Cliente` para representar a quien consume o pide en el local.
- `servicios/restaurante.py`: define la clase `Restaurante`, que guarda listas de productos y clientes y los muestra.
- `main.py`: crea los objetos de prueba, los registra en `Restaurante` y ejecuta la salida por consola.

## Reflexión
Separar el código en carpetas ayuda a no perderse cuando el proyecto crece. Si mañana toca cambiar cómo se muestra un cliente o agregar un campo al producto, se va directo a `modelos/` sin tocar la lógica de `servicios/` ni el arranque en `main.py`. Además, hace más fácil reutilizar las clases en otro lado (por ejemplo, más adelante en una interfaz).

## Ejecución
Desde la carpeta `restaurante_app/`:

```bash
python main.py