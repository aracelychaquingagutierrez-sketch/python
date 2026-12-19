class Producto:
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def mostrar_informacion(self):
        return f"Producto: {self.nombre} | Categoria: {self.categoria} | Precio: ${self.precio:.2f}"

    def __str__(self):
        return f"{self.nombre} - ${self.precio:.2f}"