# acumuladora=0
# entrada=int(input("ingrese por favor un numero: "))

# while entrada != 0:
#     acumuladora += entrada 
#     entrada=int(input("ingrese por favor un numero: "))
    
# print("fin...")
# print(f'la suma de los numeros fue igual a: {acumuladora}')

# contador=0
# while True:
#     numero=int(input("ingrese un numero:  "))
#     if numero < 0:
#         print("el numero es negativo")
#         break
#     contador +=1

# contador=0
# acumulador=0
# while True:
#     nota=int(input("ingrese la nota del estudiante (o ingrese -1 para salir): "))
#     if nota == -1:
#         break
#     contador += 1
#     acumulador += nota
#     promedio = acumulador / contador

# print(f"El promedio de las notas es: {promedio}")


# contador=0
# acumulador=0
# while True:
#     numero=int ( input ("ingrese un numero: " ))
#     contador +=1
#     acumulador += numero
#     if acumulador >=100:
#         print(f"el acumulador llego a su limite: {acumulador}")
#         print(f"La cantidad de numeros ingresados es: {contador}")
#         break

# import random
# numero_random=random.randint(1,50)
# while True:
#     intento=int(input("ingrese un numero entre el 1 y el 50: "))
#     if intento < numero_random:
#         print("el numero es muy bajo")
#     elif intento > numero_random:
#         print("el numero es muy alto")
#     else:
#         print("felicitaciones, adivinaste el numero!")
#         break

intentos = 0
while True:
    entrada=input("ingrese la contraseña: ")
    intentos +=1
    if entrada.lower() == "python123":
        print("contraseña correcta")
        break
    else:
        print("contraseña incorrecta, intente de nuevo")
    if intentos >= 3:
        print("demasiados intentos fallidos, acceso bloqueado")
        break
