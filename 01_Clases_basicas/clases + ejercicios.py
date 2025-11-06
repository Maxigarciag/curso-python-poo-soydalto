#primer ejercicio 

# class Auto:
#     def __init__(self,color,modelo,año):
#         self.color=color
#         self.modelo=modelo
#         self.año=año 
#     def estacionar(self):
#         if self.año >= 2005:
#             print(f'El {self.modelo} del {self.año} fue estacionado con éxito.')
#         else:
#             print("Auto demasiado viejo, no puede ingresar.")
        
   
# color=input("ingrese el color de su vehiculo:")
# modelo=input("ingrese el modelo de su vehiculo:")
# año=int(input("ingrese el año de su vehiculo"))

# auto1=Auto(color,modelo,año)

# if auto1.estacionar() == True:
#     print(f'el {modelo} del año {año} fue estacinado con exito')

#segundo ejercicio 

# class Auto:
#     def __init__(self, color, modelo, año, patente):
#         self.color = color
#         self.modelo = modelo
#         self.año = año
#         self.patente = patente

#     def puede_estacionar(self):
#         if self.año >= 2000:
#             print("El auto puede estacionar")
#             return True
#         else:
#             print("Auto demasiado viejo, no puede ingresar.")
#             return False

# class Estacionamiento:
#     def __init__(self):
#         self.autos_estacionados = []

#     def agregar_auto(self, auto):
#         for a in self.autos_estacionados:
#             if a.patente == auto.patente:
#                 print("El auto ya está estacionado.")
#                 return
#         self.autos_estacionados.append(auto)
#         print(f'Auto con patente {auto.patente} estacionado exitosamente.')

#     def mostrar_autos(self):
#         if not self.autos_estacionados:
#             print("No hay autos estacionados.")
#         else:
#             print("Autos estacionados:")
#             for a in self.autos_estacionados:
#                 print(f'Modelo: {a.modelo}, Patente: {a.patente}')

# parking = Estacionamiento()

# while True:
#     modelo = input("Ingrese el modelo de su vehículo: ")
#     if modelo.lower() == "salir":
#         break

#     color = input("Ingrese el color de su vehículo: ")
#     año = int(input("Ingrese el año de su vehículo: "))
#     patente = input("Ingrese la patente de su vehículo: ")

#     auto = Auto(color, modelo, año, patente)
#     if auto.puede_estacionar():
#         parking.agregar_auto(auto)

# parking.mostrar_autos()

#tercer ejercicio

# class Estudiante :
#     def __init__(self,nombre,edad):
#         self.nombre=nombre
#         self.edad=edad
#         self.notas=[]

#     def agregar_nota (self,nota):
#         if nota >=0 and nota <=10:
#             self.notas.append(nota)
#         else:
#             print("Nota inválida. Debe estar entre 0 y 10.")

#     def promedio (self):
#         if len(self.notas) ==0:
#             return 0
#         return sum(self.notas)/len(self.notas)
    
#     def __str__(self):
#         return f"estudiante: {self.nombre} , promedio: {self.promedio():.2f}"
    
# class aula :
#     def __init__(self):
#         self.estudiantes=[]
    
#     def agregar_estudiante (self,estudiante):
#         if estudiante == self .estudiantes:
#             print("El estudiante ya está en el aula.")
    
#     def mostrar_estudiantes (self):
#         for i in self.estudiantes:
#             print(i.self.estudiante())
#         else:
#             print("No hay estudiantes en el aula.")
#     def mejor_promedio (self):
#         if not self.estudiantes:
#             return None
#         mejor_estudiante = max(self.estudiantes, key=lambda est: est.promedio())
#         return mejor_estudiante
    
#     #programa principal
# aula1 = aula()
# while True:
#     alumno= input("Ingrese el nombre del estudiante (o 'salir' para terminar): ")
#     if alumno.lower() == 'salir':
#         break   
#     edad= int(input("Ingrese la edad del estudiante: "))
#     estudiante= Estudiante(alumno,edad)

#     while True:
#         try:
#             nota=float(input("Ingrese una nota (o -1 para terminar): "))
#             if nota == -1:
#                 break
#             estudiante.agregar_nota(nota)
#         except ValueError:
#             print("Por favor, ingrese un número válido para la nota.")
#     aula1.estudiantes.append(estudiante)   
# aula1.mostrar_estudiantes() 
# mejor = aula1.mejor_promedio()  
# if mejor:
#     print(f'El estudiante con el mejor promedio es: {mejor.nombre} con un promedio de {mejor.promedio():.2f}')
# # revision del codigo
# class Estudiante:
#     def __init__(self, nombre, edad):
#         self.nombre = nombre
#         self.edad = edad
#         self.notas = []

#     def agregar_nota(self, nota):
#         # Cambiá el rango si preferís 1-10 en vez de 0-10
#         if 0 <= nota <= 10:
#             self.notas.append(nota)
#         else:
#             print("Nota inválida. Debe estar entre 0 y 10.")

#     def promedio(self):
#         if len(self.notas) == 0:
#             return 0
#         return sum(self.notas) / len(self.notas)

#     def __str__(self):
#         return f"{self.nombre} (Edad: {self.edad}) - Promedio: {self.promedio():.2f}"


# class Aula:
#     def __init__(self):
#         self.estudiantes = []

#     def agregar_estudiante(self, estudiante):
#         # Evitar duplicados por nombre (podés cambiar a otra clave si querés)
#         for e in self.estudiantes:
#             if e.nombre.lower() == estudiante.nombre.lower():
#                 print(f"El estudiante '{estudiante.nombre}' ya está en el aula.")
#                 return
#         self.estudiantes.append(estudiante)
#         print(f"Estudiante '{estudiante.nombre}' agregado con éxito.")

#     def mostrar_estudiantes(self):
#         if not self.estudiantes:
#             print("No hay estudiantes en el aula.")
#             return
#         print("\n--- Lista de estudiantes ---")
#         for est in self.estudiantes:
#             print(est)  # usa __str__

#     def mejor_promedio(self):
#         if not self.estudiantes:
#             return None
#         mejor = max(self.estudiantes, key=lambda est: est.promedio())
#         return mejor


# # --- Programa principal ---
# aula1 = Aula()

# while True:
#     nombre = input("Ingrese el nombre del estudiante (o 'salir' para terminar): ").strip()
#     if nombre.lower() == 'salir':
#         break

#     # Validar edad
#     while True:
#         edad_input = input("Ingrese la edad del estudiante: ").strip()
#         try:
#             edad = int(edad_input)
#             break
#         except ValueError:
#             print("Edad inválida. Ingresá un número entero.")

#     estudiante = Estudiante(nombre, edad)

#     # Pedir notas
#     while True:
#         entrada = input("Ingrese una nota entre 0 y 10 (o 'fin' para terminar): ").strip()
#         if entrada.lower() == 'fin':
#             break
#         try:
#             nota = float(entrada)
#             estudiante.agregar_nota(nota)
#         except ValueError:
#             print("Por favor, ingrese un número válido para la nota.")

#     # Usar el método de Aula (no tocar la lista directamente)
#     aula1.agregar_estudiante(estudiante)

# # Mostrar todo y decir el mejor
# aula1.mostrar_estudiantes()
# mejor = aula1.mejor_promedio()
# if mejor:
#     print(
#         f"\nEl estudiante con el mejor promedio es: {mejor.nombre} con un promedio de {mejor.promedio():.2f}"
#     )
# else:
#     print("\nNo hay estudiantes para evaluar.")

#ultimo ejercicio

class Producto:
    def __init__(self,nombre,precio,stock):
        self.nombre=nombre
        self.precio=precio  
        self.stock=stock

    def mostrar_info(self):
            print(f'Producto: {self.nombre}, Precio: {self.precio}, Stock: {self.stock}')
        
    def vender(self,cantidad):
        if self.stock >= cantidad:
            self.stock -= cantidad
            total = self.precio * cantidad
            print(f'Se vendieron {cantidad} unidades de {self.nombre}. Total: ${total}')
        else:
            print(f'Stock insuficiente para vender {cantidad} unidades de {self.nombre}.')
 
inventario = []
while True:
     entrada=input("Desea agregar un producto al inventario? (si/no): ")
     if entrada.lower() == 'no':
        break
     nombre=input("Ingrese el nombre del producto: ")
     precio=float(input("Ingrese el precio del producto: "))
     stock=int(input("Ingrese el stock del producto: "))
     producto=Producto(nombre,precio,stock)

     inventario.append(producto)
for producto in inventario:
     producto.mostrar_info()
producto_a_vender=input("Ingrese el nombre del producto que desea vender: ")
cantidad_a_vender=int(input("Ingrese la cantidad que desea vender: "))
for producto in inventario:
    if producto.nombre.lower() == producto_a_vender.lower():
        producto.vender(cantidad_a_vender)
        break
else:
    print("Producto no encontrado en el inventario.")
    