class Persona:
    def __init__(self, nombre, edad):
        self.nombre=nombre
        self.edad=edad 

    def imprimir_nombre(self):
        print(f"el nombre de la persona es:{self.nombre} y tiene una edad de: {self.edad} años")
    

class Estudiante(Persona):
    def __init__(self, nombre, edad, grado):
        super().__init__(nombre, edad)
        self.grado=grado 
    
    def imprimir_grado(self):
        print(f"el grado del estudiante es: {self.grado}")


estudiante=Estudiante("maximo","21","2")
estudiante.imprimir_nombre()
estudiante.imprimir_grado()


class Animal:
    def __init__(self):
        pass

    def comer(self):
        print("comiendo...")

class Mamifero:
    def __init__(self):
        pass

    def amamantar(self):
        print("amamantando...")

class Ave:
    def __init__(self):
        pass

    def volar(self):
        print("volando...")

class Murcielago(Mamifero,Ave,Animal):
    def __init__(self):
        pass



murcielago=Murcielago()
murcielago.amamantar()
murcielago.comer()
murcielago.volar()