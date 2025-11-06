class Personaje:
    def __init__(self,nombre,fuerza,velocidad,salud):
        self.nombre = nombre
        self.fuerza = fuerza
        self.velocidad = velocidad
        self.salud = salud
        
    def __str__(self):
        return f"Personaje: {self.nombre}, Fuerza: {self.fuerza}, Velocidad: {self.velocidad}, Salud: {self.salud}"
    
    def __add__(self,otro):
        nuevo_nombre = f"{self.nombre} & {otro.nombre}"
        nueva_fuerza = round(((self.fuerza + otro.fuerza)/2)**1.5)
        nueva_velocidad = round(((self.velocidad + otro.velocidad)/2)**1.5)
        nueva_salud = round(((self.salud + otro.salud)/2)**1.5)
        return Personaje(nuevo_nombre,nueva_fuerza,nueva_velocidad,nueva_salud)
      

goku = Personaje("Goku",9000,8000,10000)
vegeta = Personaje("Vegeta",8500,7500,9500)
gogeta = goku + vegeta

print(goku)
print(vegeta)
print(gogeta)