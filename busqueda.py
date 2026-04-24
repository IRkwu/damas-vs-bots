from estado import estado
import math
import random

class busqueda:

    def __init__(self, EI, jugador, tablero):
        self.estado_inicial = EI
        self.estado_solucion = None
        self.jugador = jugador
        self.tablero = tablero
        self.estados_descubiertos = 0

    # Función heurística que evalúa el estado del tablero para el jugador actual.
    def calcular_heuristica(self, e):
        m = e.get_estado()
        puntos = 0

        for fila in m:
            for v in fila:
                if v == self.jugador:
                    puntos += 1
                elif v == self.jugador * 2:
                    puntos += 3
                elif v == -self.jugador:
                    puntos -= 1
                elif v == -self.jugador * 2:
                    puntos -= 3

        puntos += 0.1 * len(self.tablero.obtener_movimientos(m, self.jugador))
        puntos -= 0.1 * len(self.tablero.obtener_movimientos(m, -self.jugador))

        return puntos

    # Verificar si el juego ha terminado para el jugador actual (no tiene piezas o movimientos válidos).
    def juego_terminado(self, e, turno):
        tablero = e.get_estado()

        hay_piezas = any(tablero[i][j] * turno > 0 for i in range(8) for j in range(8))
        if not hay_piezas:
            return True

        movimientos = self.tablero.obtener_movimientos(tablero, turno)
        return len(movimientos) == 0

    # Generar un nuevo estado aplicando un movimiento al estado actual.
    def se_mueve_a(self, e, mov):
        nueva = self.tablero.aplicar_movimiento(e.get_estado(), mov)
        return estado(nueva, e, "mov", e.get_nivel() + 1)

    # Ordenar los movimientos para mejorar la eficiencia de la poda alpha-beta.
    def ordenar_movimientos(self, movimientos):
        return sorted(movimientos, key=lambda m: str(m))

    # Implementación del algoritmo minimax con poda alpha-beta para encontrar el mejor movimiento.
    def minimax_alpha_beta(self, e, profundidad, alpha, beta, maximizando):

        turno = self.jugador if maximizando else -self.jugador

        if profundidad == 0 or self.juego_terminado(e, turno):
            self.estados_descubiertos += 1
            return self.calcular_heuristica(e)

        movimientos = self.tablero.obtener_movimientos(e.get_estado(), turno)
        movimientos = self.ordenar_movimientos(movimientos)

        if maximizando:
            max_eval = -math.inf
            mejor_mov = None

            for mov in movimientos:
                hijo = self.se_mueve_a(e, mov)
                eval = self.minimax_alpha_beta(hijo, profundidad - 1, alpha, beta, False)

                if eval > max_eval:
                    max_eval = eval
                    mejor_mov = mov

                alpha = max(alpha, eval)
                if beta <= alpha:
                    break

            if profundidad == self.profundidad:
                self.estado_solucion = mejor_mov

            return max_eval

        else:
            min_eval = math.inf
            mejor_mov = None

            for mov in movimientos:
                hijo = self.se_mueve_a(e, mov)
                eval = self.minimax_alpha_beta(hijo, profundidad - 1, alpha, beta, True)

                if eval < min_eval:
                    min_eval = eval
                    mejor_mov = mov

                beta = min(beta, eval)
                if beta <= alpha:
                    break

            return min_eval

    # Iniciar la búsqueda minimax con poda alpha-beta y devolver el mejor movimiento encontrado.
    def inicia_busqueda(self):
        mejor = -math.inf
        lista = []

        for profundidad in range(2, 5):
            self.profundidad = profundidad
            self.estado_solucion = None

            valor = self.minimax_alpha_beta(
                self.estado_inicial,
                profundidad,
                -math.inf,
                math.inf,
                True
            )

            lista.append((self.estado_solucion, valor))
            mejor = max(mejor, valor)

        mejores = [mov for mov, val in lista if val == mejor]
        self.estado_solucion = mejores[0] if mejores else self.estado_solucion
        
        print("Estados descubiertos:", self.estados_descubiertos)

        return self.estado_solucion