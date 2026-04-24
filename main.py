# Integrantes: Alvaro Ramos, Elias Soto, Diego Leiva
from jugador import jugador
from tablero import tablero

def menu():
    print("********* BIENVENIDOS A LAS DAMAS *********")
    print("1. Humano vs Bot")
    print("2. Humano vs Humano")
    print("3. Bot vs Bot")
    print("0. Salir")

    opcion = input("Elige una opción: ")
    return opcion


if __name__ == "__main__":
    while True:
        opcion = menu()

        if opcion == "1":
            print("\n--- Humano vs Bot ---")
            nombre = input("Ingrese el nombre del jugador: ")
            humano = jugador(nombre, False)
            bot = jugador("BOT", True)

            damas = tablero(humano, bot)
            damas.inicia_partida()

        elif opcion == "2":
            print("\n--- Humano vs Humano ---")
            nombre1 = input("Ingrese el nombre del Jugador 1: ")
            nombre2 = input("Ingrese el nombre del Jugador 2: ")

            humano1 = jugador(nombre1, False)
            humano2 = jugador(nombre2, False)

            damas = tablero(humano1, humano2)
            damas.inicia_partida()

        elif opcion == "3":
            print("\n--- Bot vs Bot ---")
            bot1 = jugador("BOT 1", True)
            bot2 = jugador("BOT 2", True)

            damas = tablero(bot1, bot2)
            damas.inicia_partida()

        elif opcion == "0":
            print("Saliendo del juego...")
            break

        else:
            print("Opción inválida, intenta de nuevo.\n")