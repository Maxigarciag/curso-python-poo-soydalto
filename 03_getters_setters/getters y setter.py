class Persona:
    def __init__(self, nombre, edad):
        self._nombre = nombre
        self._edad = edad

    # def get_nombre(self):
    #     return self._nombre
    
    @property
    def nombre(self):
        return self._nombre
    
    # def set_nombre(self, new_nombre):
    #     self._nombre = new_nombre
    @nombre.setter
    def nombre(self, new_nombre):
        self._nombre = new_nombre

    
persona=Persona("Juan", 30)

# nombre=persona.get_nombre()
nombre=persona.nombre
print(nombre)  # Salida: Juan

#nombre=persona.get_nombre()
persona.nombre = "Pedro"
nombre=persona.nombre
print(nombre) # Salida: Pedro