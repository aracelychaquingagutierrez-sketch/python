
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante
import sys, os
sys.path.append(os.path.dirname(os.path.abspath(_file_)))

def main():
    restaurante = Restaurante("La Cazuela")

    cafe = Producto("Cafe pasado", 1.75, "Bebida")
    seco = Producto("Seco de pollo", 4.50, "Plato fuerte")
    encebollado = Producto("Encebollado", 4.00, "Plato fuerte")

    cliente1 = Cliente("Andres Paredes", "andres.p@correo.com", 2)
    cliente2 = Cliente("Valeria Mora", "vmora@correo.com", 4)

    restaurante.agregar_producto(cafe)
    restaurante.agregar_producto(seco)
    restaurante.agregar_producto(encebollado)

    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    print(f"=== MENU - {restaurante.nombre} ===")
    restaurante.mostrar_productos()

    print("\n=== CLIENTES REGISTRADOS ===")
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()