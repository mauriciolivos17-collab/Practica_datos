from personas import Estudiante, Profesor

class RegistroPersonas:
    def __init__(self):
        self.registros = []

    def agregar_persona(self, persona):
        self.registros.append(persona)

    def mostrar_registros(self):
        if not self.registros:
            print("\nNo hay registros aún.\n")
        else:
            print("\n--- LISTA DE REGISTROS ---")
            for p in self.registros:
                print(p.mostrar())
            print()

    def borrar_por_documento(self, documento):
        for persona in self.registros:
            if persona.documento == documento:
                self.registros.remove(persona)
                return True
        return False
