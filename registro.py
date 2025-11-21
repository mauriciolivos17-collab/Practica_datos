from personas import *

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
    
    def buscar(self,documento):
        for persona in self.registros:
            if persona.documento == documento:
                return persona
        return None
    def modificar(self,documento):
        persona = self.buscar(documento)

        if persona is None:
          return False

        print(f"se modifca los datos de {persona.nombre.upper()} ")
        ("dejar en blanco los datos no desea eliminar")
        nuevo_nombre = input(f"nombre actual {persona.nombre}:").strip()
        if nuevo_nombre:
            persona.nombre = nuevo_nombre
        
        nuevo_edad = input(f"edad actual {persona.edad}:")
        if nuevo_edad :
            persona.edad = nuevo_edad

        nuevo_documento = input(f"documento actual {persona.documento}:").strip()
        if nuevo_documento:
            persona.documento = nuevo_documento
        nuevo_correo = input(f"correo actual {persona.correo}:").strip()
        if nuevo_correo:
           persona.correo = nuevo_correo  
        return True
                    
 