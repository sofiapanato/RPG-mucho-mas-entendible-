import pygame
import sys
from settings import ANCHO, ALTO, FPS, DIALOGOS_GAME, COLOR_FONDO
from player import crear_jugadora, mover_jugadora, crear_objeto_mapa
from dialogos import crear_sistema_dialogos, iniciar_dialogo, siguiente_linea, dibujar_dialogo

# Importar minijuegos simplificados
from misiones.spaceinvaders import (
    crear_mision_spaceinvaders, actualizar_spaceinvaders,
    manejar_eventos_spaceinvaders, dibujar_spaceinvaders
)
from misiones.acertijo import (
    crear_mision_tetris, actualizar_tetris,
    manejar_eventos_tetris, dibujar_tetris
)
from misiones.peleafinal import (
    crear_mision_pelea_final, actualizar_pelea_final,
    manejar_eventos_pelea_final, dibujar_pelea_final
)

pygame.init()
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Cyber-Desinfección RPG")
reloj = pygame.time.Clock()

# PERSONAJES Y OBJETOS
jugadora = crear_jugadora(ANCHO // 2, ALTO // 2)
dialogos = crear_sistema_dialogos(ANCHO, ALTO)

# Sala 1
npc_kernel = crear_objeto_mapa(350, 100, 'assets/sprites/kernel.png', 50, 50)
consola_mision1 = crear_objeto_mapa(650, 250, 'assets/sprites/terminal.png', 50, 50)

# Sala 2
terminal_b = crear_objeto_mapa(600, 100, 'assets/sprites/terminal.png', 50, 50)
consola_mision2 = crear_objeto_mapa(360, 50, 'assets/sprites/terminal.png', 50, 50)

# Sala 3
consola_jefe = crear_objeto_mapa(360, 200, 'assets/sprites/terminal.png', 60, 60)

# PROGRESO
misiones_completadas = [False, False, False]
sala_actual = 1
estado_juego = "EXPLORACION"

mision1 = None
mision2 = None
mision3 = None

def dibujar_hud(superficie):
    fuente = pygame.font.Font(None, 28)
    txt_corazones = fuente.render(f" Corazones: {jugadora['corazones']}", True, (255, 80, 80))
    txt_sala = fuente.render(f"Sala: {sala_actual}/3", True, (200, 200, 255))
    superficie.blit(txt_corazones, (20, 20))
    superficie.blit(txt_sala, (20, 50))


# BUCLE PRINCIPAL
while True:
    reloj.tick(FPS)
    teclas = pygame.key.get_pressed()

    # EVENTOS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # CHEAT (K)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_k:
            if estado_juego == "MISION_1" and mision1:
                mision1["completado"] = True
                mision1["listo_para_salir"] = True
            elif estado_juego == "MISION_2" and mision2:
                mision2["completed"] = True
            elif estado_juego == "MISION_3" and mision3:
                mision3["completado"] = True

        # CONTROLES EXPLORACIÓN
        if estado_juego == "EXPLORACION":
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_e, pygame.K_SPACE):
                    if dialogos["activo"]:
                        siguiente_linea(dialogos)
                    else:
                        rect_j = jugadora["rect"]
                        if sala_actual == 1:
                            if rect_j.colliderect(npc_kernel["rect"]):
                                iniciar_dialogo(dialogos, "KERNEL-01", DIALOGOS_GAME["KERNEL_01"])
                            elif rect_j.colliderect(consola_mision1["rect"]):
                                if not misiones_completadas[0]:
                                    mision1 = crear_mision_spaceinvaders(ANCHO, ALTO)
                                    estado_juego = "MISION_1"

                        elif sala_actual == 2:
                            if rect_j.colliderect(terminal_b["rect"]):
                                iniciar_dialogo(dialogos, "TERMINAL B", DIALOGOS_GAME["TERMINAL_B"])
                            elif rect_j.colliderect(consola_mision2["rect"]):
                                if misiones_completadas[0] and not misiones_completadas[1]:
                                    mision2 = crear_mision_tetris(ANCHO, ALTO)
                                    estado_juego = "MISION_2"

                        elif sala_actual == 3:
                            if rect_j.colliderect(consola_jefe["rect"]):
                                if misiones_completadas[1] and not misiones_completadas[2]:
                                    mision3 = crear_mision_pelea_final(ANCHO, ALTO, jugadora["corazones"])
                                    estado_juego = "MISION_3"

        elif estado_juego == "MISION_1":
            manejar_eventos_spaceinvaders(mision1, event)
        elif estado_juego == "MISION_2":
            manejar_eventos_tetris(mision2, event)
        elif estado_juego == "MISION_3":
            manejar_eventos_pelea_final(mision3, event)

    # --- LÓGICA / ACTUALIZACIONES ---
    if estado_juego == "EXPLORACION":
        if not dialogos["activo"]:
            mover_jugadora(jugadora, teclas, ANCHO, ALTO)

            # TRANSICIONES ENTRE SALAS
            rect_j = jugadora["rect"]
            if rect_j.right >= ANCHO and sala_actual == 1 and misiones_completadas[0]:
                sala_actual = 2
                rect_j.left = 20
            elif rect_j.left <= 0 and sala_actual == 2:
                sala_actual = 1
                rect_j.right = ANCHO - 20
            elif rect_j.right >= ANCHO and sala_actual == 2 and misiones_completadas[1]:
                sala_actual = 3
                rect_j.left = 20
            elif rect_j.left <= 0 and sala_actual == 3:
                sala_actual = 2
                rect_j.right = ANCHO - 20

    elif estado_juego == "MISION_1":
        actualizar_spaceinvaders(mision1, teclas)
        if mision1["completado"]:
            if not misiones_completadas[0]:
                misiones_completadas[0] = True
                jugadora["corazones"] += 2
            sala_actual = 2
            jugadora["rect"].topleft = (50, ALTO // 2)
            estado_juego = "EXPLORACION"

    elif estado_juego == "MISION_2":
        actualizar_tetris(mision2)
        if mision2["completed"]:
            if not misiones_completadas[1]:
                misiones_completadas[1] = True
                jugadora["corazones"] += 2
            sala_actual = 3
            jugadora["rect"].topleft = (50, ALTO // 2)
            estado_juego = "EXPLORACION"

    elif estado_juego == "MISION_3":
        actualizar_pelea_final(mision3, teclas)
        if mision3["completado"]:
            if not misiones_completadas[2]:
                misiones_completadas[2] = True
                jugadora["corazones"] += 2
            estado_juego = "EXPLORACION"

    # --- DIBUJAR ---
    pantalla.fill(COLOR_FONDO)

    if estado_juego == "EXPLORACION":
        if sala_actual == 1:
            pantalla.blit(npc_kernel["imagen"], npc_kernel["rect"])
            pantalla.blit(consola_mision1["imagen"], consola_mision1["rect"])
        elif sala_actual == 2:
            pantalla.blit(terminal_b["imagen"], terminal_b["rect"])
            pantalla.blit(consola_mision2["imagen"], consola_mision2["rect"])
        elif sala_actual == 3:
            pantalla.blit(consola_jefe["imagen"], consola_jefe["rect"])

        pantalla.blit(jugadora["imagen"], jugadora["rect"])
        dibujar_hud(pantalla)
        dibujar_dialogo(dialogos, pantalla)

    elif estado_juego == "MISION_1":
        dibujar_spaceinvaders(mision1, pantalla)
    elif estado_juego == "MISION_2":
        dibujar_tetris(mision2, pantalla)
    elif estado_juego == "MISION_3":
        dibujar_pelea_final(mision3, pantalla)

    pygame.display.flip()