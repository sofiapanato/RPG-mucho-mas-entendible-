import pygame
import random

# Constantes del tablero
GRID_ANCHO = 8
GRID_ALTO = 12
TAM_BLOQUE = 35

COLORES_PIEZAS = [
    (0, 255, 200),
    (255, 0, 100),
    (255, 200, 0),
    (0, 150, 255)
]

def crear_mision_tetris(ancho=800, alto=600):
    """
    Crea la estructura del juego tipo Tetris usando un diccionario.
    """
    offset_x = (ancho - (GRID_ANCHO * TAM_BLOQUE)) // 2
    offset_y = (alto - (GRID_ALTO * TAM_BLOQUE)) // 2

    # Matriz 8x12 llena de 0s
    tablero = [[0 for _ in range(GRID_ANCHO)] for _ in range(GRID_ALTO)]

    estado = {
        "ancho": ancho,
        "alto": alto,
        "offset_x": offset_x,
        "offset_y": offset_y,
        "tablero": tablero,
        "filas_completadas": 0,
        "filas_meta": 3,
        "completed": False,
        "fallado": False,
        "listo_para_salir": False,
        "timer_caida": 0,
        "velocidad_caida": 25,
        "pieza": [],
        "pieza_x": 0,
        "pieza_y": 0,
        "color_pieza": (255, 255, 255),
        "fuente": pygame.font.Font(None, 32)
    }

    generar_nueva_pieza(estado)
    return estado


def generar_nueva_pieza(estado):
    tipo = random.choice([1, 2, 3])
    estado["color_pieza"] = random.choice(COLORES_PIEZAS)

    if tipo == 1:
        estado["pieza"] = [(0, 0)]
    elif tipo == 2:
        estado["pieza"] = [(0, 0), (1, 0)]
    elif tipo == 3:
        estado["pieza"] = [(0, 0), (0, 1)]

    estado["pieza_x"] = GRID_ANCHO // 2 - 1
    estado["pieza_y"] = 0

    if not es_posicion_valida(estado, estado["pieza_x"], estado["pieza_y"], estado["pieza"]):
        estado["fallado"] = True


def es_posicion_valida(estado, px, py, pieza):
    for bx, by in pieza:
        nx, ny = px + bx, py + by
        if nx < 0 or nx >= GRID_ANCHO or ny >= GRID_ALTO:
            return False
        if ny >= 0 and estado["tablero"][ny][nx] != 0:
            return False
    return True


def fijar_pieza(estado):
    for bx, by in estado["pieza"]:
        nx, ny = estado["pieza_x"] + bx, estado["pieza_y"] + by
        if 0 <= ny < GRID_ALTO and 0 <= nx < GRID_ANCHO:
            estado["tablero"][ny][nx] = estado["color_pieza"]

    verificar_filas(estado)
    if not estado["completed"] and not estado["fallado"]:
        generar_nueva_pieza(estado)


def verificar_filas(estado):
    nuevas_filas = []
    for fila in estado["tablero"]:
        if all(celda != 0 for celda in fila):
            estado["filas_completadas"] += 1
        else:
            nuevas_filas.append(fila)

    while len(nuevas_filas) < GRID_ALTO:
        nuevas_filas.insert(0, [0 for _ in range(GRID_ANCHO)])

    estado["tablero"] = nuevas_filas

    if estado["filas_completadas"] >= estado["filas_meta"]:
        estado["completed"] = True


def manejar_eventos_tetris(estado, evento):
    if evento.type == pygame.KEYDOWN:
        if estado["completed"] and evento.key == pygame.K_SPACE:
            estado["listo_para_salir"] = True
            return

        if estado["fallado"] and evento.key == pygame.K_r:
            nuevo_estado = crear_mision_tetris(estado["ancho"], estado["alto"])
            estado.update(nuevo_estado)
            return

        if not estado["completed"] and not estado["fallado"]:
            if evento.key in (pygame.K_LEFT, pygame.K_a):
                if es_posicion_valida(estado, estado["pieza_x"] - 1, estado["pieza_y"], estado["pieza"]):
                    estado["pieza_x"] -= 1
            elif evento.key in (pygame.K_RIGHT, pygame.K_d):
                if es_posicion_valida(estado, estado["pieza_x"] + 1, estado["pieza_y"], estado["pieza"]):
                    estado["pieza_x"] += 1
            elif evento.key in (pygame.K_DOWN, pygame.K_s):
                if es_posicion_valida(estado, estado["pieza_x"], estado["pieza_y"] + 1, estado["pieza"]):
                    estado["pieza_y"] += 1
                else:
                    fijar_pieza(estado)
            elif evento.key == pygame.K_SPACE:
                while es_posicion_valida(estado, estado["pieza_x"], estado["pieza_y"] + 1, estado["pieza"]):
                    estado["pieza_y"] += 1
                fijar_pieza(estado)


def actualizar_tetris(estado):
    if estado["completed"] or estado["fallado"]:
        return

    estado["timer_caida"] += 1
    if estado["timer_caida"] >= estado["velocidad_caida"]:
        estado["timer_caida"] = 0
        if es_posicion_valida(estado, estado["pieza_x"], estado["pieza_y"] + 1, estado["pieza"]):
            estado["pieza_y"] += 1
        else:
            fijar_pieza(estado)


def dibujar_tetris(estado, superficie):
    superficie.fill((20, 20, 35))

    # Dibujar tablero y bloques
    for y in range(GRID_ALTO):
        for x in range(GRID_ANCHO):
            px = estado["offset_x"] + x * TAM_BLOQUE
            py = estado["offset_y"] + y * TAM_BLOQUE
            rect = pygame.Rect(px, py, TAM_BLOQUE - 2, TAM_BLOQUE - 2)

            color = estado["tablero"][y][x] if estado["tablero"][y][x] != 0 else (40, 40, 60)
            pygame.draw.rect(superficie, color, rect, border_radius=4)

    # Dibujar pieza actual
    if not estado["completed"] and not estado["fallado"]:
        for bx, by in estado["pieza"]:
            px = estado["offset_x"] + (estado["pieza_x"] + bx) * TAM_BLOQUE
            py = estado["offset_y"] + (estado["pieza_y"] + by) * TAM_BLOQUE
            rect = pygame.Rect(px, py, TAM_BLOQUE - 2, TAM_BLOQUE - 2)
            pygame.draw.rect(superficie, estado["color_pieza"], rect, border_radius=4)

    # HUD
    txt_meta = estado["fuente"].render(f"FILAS LIMPIADAS: {estado['filas_completadas']}/{estado['filas_meta']}", True, (255, 255, 255))
    superficie.blit(txt_meta, (20, 20))

    if estado["completed"]:
        txt_win = estado["fuente"].render("¡MEMORIA OPTIMIZADA!", True, (0, 255, 150))
        txt_code = estado["fuente"].render("CÓDIGO REVELADO: [ 1012 ]", True, (255, 255, 0))
        txt_inst = estado["fuente"].render("Presiona ESPACIO para continuar...", True, (200, 200, 200))

        superficie.blit(txt_win, txt_win.get_rect(center=(estado["ancho"] // 2, estado["alto"] // 2 - 40)))
        superficie.blit(txt_code, txt_code.get_rect(center=(estado["ancho"] // 2, estado["alto"] // 2 + 10)))
        superficie.blit(txt_inst, txt_inst.get_rect(center=(estado["ancho"] // 2, estado["alto"] // 2 + 60)))

    elif estado["fallado"]:
        txt_fail = estado["fuente"].render("MEMORIA SATURADA. Presiona R para reiniciar", True, (255, 50, 50))
        superficie.blit(txt_fail, txt_fail.get_rect(center=(estado["ancho"] // 2, estado["alto"] // 2)))