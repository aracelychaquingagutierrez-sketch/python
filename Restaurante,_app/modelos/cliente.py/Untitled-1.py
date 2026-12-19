class Cliente:
    def __init__(self, nombre, correo, mesa):
        self.nombre = nombre
        self.correo = correo
        self.mesa = mesa

    def mostrar_informacion(self):
        return f"Cliente: {self.nombre} | Correo: {self.correo} | Mesa: {self.mesa}"

    def __str__(self):
        return f"{self.nombre} (Mesa {self.mesa})"