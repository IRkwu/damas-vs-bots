from estado import estado
import copy

class tablero:

    def __init__(self, jugador1, jugador2):
        self.jugador1 = jugador1
        self.jugador2 = jugador2

        self.jugador1.set_color(1)
        self.jugador2.set_color(-1)

        self.matriz = self.crear_tablero()

    def crear_tablero(self):
        tablero = [[0 for _ in range(8)] for _ in range(8)]

        for i in range(8):
            for j in range(8):
                if (i + j) % 2 == 1:
                    if i < 3:
                        tablero[i][j] = -1
                    elif i > 4:
                        tablero[i][j] = 1
        return tablero

    def imprimir(self):
        print("\nTABLERO:\n")

        RESET = "\033[0m"
        ROJO = "\033[91m"
        AZUL = "\033[94m"

        print("   +" + "---"*8 + "+")

        for i in range(8):
            fila = f"{i}  |"

            for j in range(8):
                if (i + j) % 2 == 0:
                    fila += " . "
                else:
                    val = self.matriz[i][j]

                    if val == 0:
                        fila += " _ "
                    elif val == 1:
                        fila += AZUL + " b " + RESET
                    elif val == -1:
                        fila += ROJO + " n " + RESET
                    elif val == 2:
                        fila += AZUL + " B " + RESET
                    elif val == -2:
                        fila += ROJO + " N " + RESET

            fila += "|"
            print(fila)

        print("   +" + "---"*8 + "+")
        print("     0  1  2  3  4  5  6  7")

#Restricciones y Reglas del juego.

    # Verificar que el movimiento esté dentro del tablero.
    def dentro(self, i, j):
        return 0 <= i < 8 and 0 <= j < 8

    # Verificar que la pieza sea propia o enemiga.
    def es_propia(self, pieza, jugador):
        return pieza * jugador > 0

    # Verificar que la pieza sea enemiga.
    def es_enemiga(self, pieza, jugador):
        return pieza * jugador < 0

    # función para direcciones (incluye damas)
    def obtener_direcciones(self, pieza, jugador):
        if abs(pieza) == 2:
            return [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        return [(-1, -1), (-1, 1)] if jugador == 1 else [(1, -1), (1, 1)]

    # Coronación: Si una pieza normal llega al lado opuesto del tablero, se convierte en dama.
    def coronar(self, tablero, pieza, ni, nj):
        if pieza == 1 and ni == 0:
            tablero[ni][nj] = 2
        elif pieza == -1 and ni == 7:
            tablero[ni][nj] = -2

    # Verificar que el movimiento simple sea válido (moverse diagonalmente hacia adelante).
    def movimiento_simple_valido(self, t, i, j, ni, nj, jugador):
        if not self.dentro(ni, nj) or t[ni][nj] != 0:
            return False

        pieza = t[i][j]

        if not self.es_propia(pieza, jugador):
            return False

        if abs(pieza) == 2:
            return abs(ni - i) == 1 and abs(nj - j) == 1

        if jugador == 1 and ni != i - 1:
            return False
        if jugador == -1 and ni != i + 1:
            return False

        return abs(nj - j) == 1

    # Verificar que la captura sea válida.
    def captura_valida(self, t, i, j, ni, nj, jugador):
        if not self.dentro(ni, nj) or t[ni][nj] != 0:
            return False

        if abs(ni - i) != 2:
            return False

        mi = (i + ni) // 2
        mj = (j + nj) // 2

        return self.es_enemiga(t[mi][mj], jugador)

    # Obtener todos los movimientos válidos para un jugador dado el estado actual del tablero.
    def obtener_movimientos(self, t, jugador):
        movimientos = []
        capturas = []

        for i in range(8):
            for j in range(8):
                if self.es_propia(t[i][j], jugador):
                    capturas += self.obtener_capturas(t, i, j, jugador, [(i, j)])
                    movimientos += self.obtener_simples(t, i, j, jugador)

        if capturas:
            max_len = max(len(c) for c in capturas)
            capturas = [c for c in capturas if len(c) == max_len]
            return capturas

        return movimientos

    # Obtener movimientos simples (moverse diagonalmente hacia adelante) para una pieza específica.
    def obtener_simples(self, t, i, j, jugador):
        movimientos = []
        pieza = t[i][j]
        dirs = self.obtener_direcciones(pieza, jugador)

        for di, dj in dirs:
            ni, nj = i + di, j + dj
            if self.movimiento_simple_valido(t, i, j, ni, nj, jugador):
                movimientos.append([(i, j), (ni, nj)])

        return movimientos

    # Obtener capturas (saltar sobre una pieza enemiga) para una pieza específica.
    def obtener_capturas(self, t, i, j, jugador, camino):
        capturas = []
        pieza = t[i][j]

        dirs_base = self.obtener_direcciones(pieza, jugador)
        dirs = [(2*di, 2*dj) for di, dj in dirs_base]

        hubo_captura = False

        for di, dj in dirs:
            ni, nj = i + di, j + dj

            if self.captura_valida(t, i, j, ni, nj, jugador):
                nuevo = copy.deepcopy(t)

                pieza = nuevo[i][j]
                nuevo[i][j] = 0
                nuevo[ni][nj] = pieza

                mi = (i + ni) // 2
                mj = (j + nj) // 2
                nuevo[mi][mj] = 0

                nuevo_camino = camino + [(ni, nj)]

                siguientes = self.obtener_capturas(nuevo, ni, nj, jugador, nuevo_camino)

                if siguientes:
                    capturas.extend(siguientes)
                else:
                    capturas.append(nuevo_camino)

                hubo_captura = True

        if not hubo_captura:
            return []

        return capturas

    # Aplicar un movimiento al tablero y devolver el nuevo estado del tablero.
    def aplicar_movimiento(self, t, mov):
        nuevo = copy.deepcopy(t)

        for k in range(len(mov) - 1):
            (i, j) = mov[k]
            (ni, nj) = mov[k + 1]

            pieza = nuevo[i][j]

            nuevo[i][j] = 0
            nuevo[ni][nj] = pieza

            if abs(ni - i) == 2:
                mi = (i + ni) // 2
                mj = (j + nj) // 2
                nuevo[mi][mj] = 0

        final_i, final_j = mov[-1]
        self.coronar(nuevo, nuevo[final_i][final_j], final_i, final_j)

        return nuevo

    # Iniciar el juego y alternar turnos entre los jugadores hasta que el juego termine.
    def inicia_partida(self):
        turno = 1
        historial = []

        while True:
            self.imprimir()
            
            # Verificar si el estado del tablero se ha repetido para evitar ciclos infinitos.
            estado_tablero = str(self.matriz)
    
            if estado_tablero in historial:
                print("Tablero repetido. Empate.")
                break
            
            historial.append(estado_tablero)

            jugador_actual = self.jugador1 if turno == 1 else self.jugador2
            estado_actual = estado(self.matriz, None, "", 0)

            mov = jugador_actual.toma_turno(estado_actual, self)

            if mov is None:
                ganador = "Jugador 2" if turno == 1 else "Jugador 1"
                print(f"Fin del juego. Gana {ganador}")
                break

            if mov not in self.obtener_movimientos(self.matriz, turno):
                print("Movimiento inválido")
                continue

            self.matriz = self.aplicar_movimiento(self.matriz, mov)
            turno *= -1