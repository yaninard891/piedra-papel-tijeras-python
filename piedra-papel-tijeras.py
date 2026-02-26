nombre1 = input("Ingrese el nombre del Jugador 1: ")
nombre2 = input("Ingrese el nombre del Jugador 2: ")

jugador1 = input("Jugador 1, elige piedra, papel o tijeras: ")
jugador2 = input("Jugador 2, elige piedra, papel o tijeras: ")

condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
condicion2 = jugador1 == "papel" and jugador2 == "piedra"
condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

if jugador1 == jugador2:
    print("Empate!")
elif condicion1 or condicion2 or condicion3:
    print("Ha ganado:", nombre1)
else:
    print("Ha ganado:", nombre2)