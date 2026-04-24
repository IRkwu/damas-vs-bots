from busqueda import busqueda

class jugador:

    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.es_bot = tipo
        self.color = None

    def set_color(self, color):
        self.color = color

    def toma_turno(self, estado, tablero):
        if self.es_bot:
            bot = busqueda(estado, self.color, tablero)
            return bot.inicia_busqueda()

        print(f"\nTurno de {self.nombre}")
        print("Ingrese valores entre 0 y 7")

        while True:
            try:
                i = int(input("Fila origen: "))
                j = int(input("Col origen: "))
                ni = int(input("Fila destino: "))
                nj = int(input("Col destino: "))

                mov = [(i, j), (ni, nj)]

                if mov in tablero.obtener_movimientos(estado.get_estado(), self.color):
                    return mov
                else:
                    print("Movimiento inválido")

            except ValueError:
                print("Entrada inválida")