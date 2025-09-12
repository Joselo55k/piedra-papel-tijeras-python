
nombre1 = input("ingrese nombre del jugador 1: ")
nombre2 = input("ingrese nombre del jugador 2: ")
intentos = int(input("Ingrese la cantidad de partidos a disputar: "))

Winj1 = 0
Winj2 = 0
fin = False

while intentos > 0:

    jugador1 = input("Hola " + nombre1 + ", que eliges piedra, papel o tijeras")
    jugador2 = input("Hola " + nombre2 + ", que eliges piedra, papel o tijeras")

    condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

    if jugador1 == jugador2:
        print("Empate, no suman puntos")
    elif condicion1 or condicion2 or condicion3:
        print("Punto para : ", nombre1)
        Winj1 += 1
    else:
        print("Punto para : ", nombre2)
        Winj2 += 1
    intentos -= 1

if Winj1 > Winj2:
    print("Ha Ganado : " + nombre1 + " " + str(Winj1) + " a " + str(Winj2))
elif Winj1 == Winj2:
    print("Es un Empate " + str(Winj2) + " a " + str(Winj1))
else:
    print("Ha Ganado : " + nombre2 + " " + str(Winj2) + " a " + str(Winj1))