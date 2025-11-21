class Persona:
    def __init__(self, nombre, edad, documento, correo):
        self.nombre = nombre
        self.edad = edad
        self.documento = documento
        self.correo = correo

    def mostrar(self):
        return f"Nombre: {self.nombre}, Edad: {self.edad}, Documento: {self.documento}, Correo: {self.correo}"


class Estudiante(Persona):
    pass


class Profesor(Persona):
    pass
