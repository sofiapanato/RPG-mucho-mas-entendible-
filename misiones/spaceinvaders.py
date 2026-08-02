import pygame
import random

def crear_mision_spaceinvaders(ancho=800, alto=600):
    """
    Crea el estado inicial del minijuego Space Invaders usando un diccionario.
    """
    try:
        fondo = pygame.image.load('assets/sprites/backgrounds/spaceinvaders.png').convert()
        fondo = pygame.transform.scale(fondo, (ancho, alto))
    except Exception:
        fondo = None

    try:
        img_nave = pygame.image.load('assets/sprites/nave.png').convert_alpha()
        img_nave = pygame.transform.scale(img_nave, (50, 50))
    except Exception:
        img_nave = pygame.Surface((50, 50))
        img_nave.fill((0, 255, 200))

    nave_rect = img_nave.get_rect(center=(ancho // 2, alto - 60))

    estado = {
        "ancho": ancho,
        "alto": alto,
        "fondo": fondo,
        "img_nave": img_nave,
        "nave_rect": nave_rect,
        "velocidad_nave": 6,
        "nivel_actual": 1,
        "completado": False,
        "fallado": False,
        "listo_para_salir": False,
        "balas_jugador": [],     # Lista de diccionarios: {"rect": ..., "vel_y": ...}
        "balas_enemigos": [],    # Lista de disparos enemigos
        "virus_lista": [],       # Lista de Rects de los virus
        "direccion_virus": 1,    # 1 hacia la derecha, -1 hacia la izquierda
        "vel_virus_x": 3,
        "contador_frames": 0,
        "fuente": pygame.font.Font(None, 36)
    }

    iniciar_nivel_spaceinvaders(estado, 1)
    return estado


def iniciar_nivel_spaceinvaders(estado, nivel):
    """
    Genera los virus en filas y columnas usando bucles for.
    """
    estado["nivel_actual"] = nivel
    estado["fallado"] = False
    estado["balas_jugador"].clear()
    estado["balas_enemigos"].clear()
    estado["virus_lista"].clear()

    # Ubicar nave al centro
    estado["nave_rect"].center = (estado["ancho"] // 2, estado["alto"] - 60)

    filas = 3
    columnas = 6 + nivel

    for fila in range(filas):
        for col in range(columnas):
            x = 100 + col * 60
            y = 50 + fila * 50
            virus_rect = pygame.Rect(x, y, 40, 40)
            estado["virus_lista"].append(virus_rect)

    estado["vel_virus_x"] = 2 + nivel
    estado["direccion_virus"] = 1


def actualizar_spaceinvaders(estado, teclas):
    """
    Lógica principal: movimientos, disparos y colisiones.
    """
    if estado["completado"] or estado["fallado"]:
        return

    estado["contador_frames"] += 1

    # --- MOVIMIENTO JUGADOR ---
    if (teclas[pygame.K_LEFT] or teclas[pygame.K_a]) and estado["nave_rect"].left > 0:
        estado["nave_rect"].x -= estado["velocidad_nave"]
    if (teclas[pygame.K_RIGHT] or teclas[pygame.K_d]) and estado["nave_rect"].right < estado["ancho"]:
        estado["nave_rect"].x += estado["velocidad_nave"]

    # --- MOVER BALAS JUGADOR ---
    balas_vivas = []
    for bala in estado["balas_jugador"]:
        bala["rect"].y += bala["vel_y"]
        if bala["rect"].bottom > 0:
            balas_vivas.append(bala)
    estado["balas_jugador"] = balas_vivas

    # --- MOVER BALAS ENEMIGAS ---
    balas_e_vivas = []
    for bala in estado["balas_enemigos"]:
        bala["rect"].y += bala["vel_y"]
        if bala["rect"].top < estado["alto"]:
            balas_e_vivas.append(bala)
    estado["balas_enemigos"] = balas_e_vivas

    # --- MOVER VIRUS Y CAMBIO DE DIRECCIÓN ---
    mover_abajo = False
    for v in estado["virus_lista"]:
        if (v.right >= estado["ancho"] and estado["direccion_virus"] > 0) or \
           (v.left <= 0 and estado["direccion_virus"] < 0):
            estado["direccion_virus"] *= -1
            mover_abajo = True
            break

    for v in estado["virus_lista"]:
        v.x += estado["vel_virus_x"] * estado["direccion_virus"]
        if mover_abajo:
            v.y += 15

        # Si un virus llega a la altura del jugador, pierde
        if v.bottom >= estado["nave_rect"].top:
            estado["fallado"] = True

    # --- DISPARO ENEMIGO (EN NIVEL 3) ---
    if estado["nivel_actual"] == 3 and len(estado["virus_lista"]) > 0:
        if estado["contador_frames"] % 40 == 0:
            tirador = random.choice(estado["virus_lista"])
            bala_e = {
                "rect": pygame.Rect(tirador.centerx - 2, tirador.bottom, 4, 12),
                "vel_y": 5
            }
            estado["balas_enemigos"].append(bala_e)

    # --- COLISIONES: BALA VS VIRUS ---
    virus_restantes = []
    for v in estado["virus_lista"]:
        impactado = False
        for bala in estado["balas_jugador"]:
            if v.colliderect(bala["rect"]):
                impactado = True
                estado["balas_jugador"].remove(bala)
                break
        if not impactado:
            virus_restantes.append(v)

    estado["virus_lista"] = virus_restantes

    # --- COLISIONES: BALA ENEMIGA VS JUGADOR ---
    for bala in estado["balas_enemigos"]:
        if estado["nave_rect"].colliderect(bala["rect"]):
            estado["fallado"] = True
            break

    # --- CONDICIÓN DE VICTORIA / AVANCE ---
    if len(estado["virus_lista"]) == 0:
        if estado["nivel_actual"] < 3:
            iniciar_nivel_spaceinvaders(estado, estado["nivel_actual"] + 1)
        else:
            estado["completado"] = True


def manejar_eventos_spaceinvaders(estado, evento):
    """
    Maneja teclas individuales como ESPACIO o R.
    """
    if evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_SPACE:
            if estado["completado"]:
                estado["listo_para_salir"] = True
            elif not estado["fallado"] and len(estado["balas_jugador"]) < 3:
                # Crear bala del jugador
                bala = {
                    "rect": pygame.Rect(estado["nave_rect"].centerx - 2, estado["nave_rect"].top, 4, 12),
                    "vel_y": -8
                }
                estado["balas_jugador"].append(bala)

        elif evento.key == pygame.K_r and estado["fallado"]:
            iniciar_nivel_spaceinvaders(estado, estado["nivel_actual"])


def dibujar_spaceinvaders(estado, superficie):
    if estado["fondo"]:
        superficie.blit(estado["fondo"], (0, 0))
    else:
        superficie.fill((10, 10, 25))

    # Dibujar nave
    superficie.blit(estado["img_nave"], estado["nave_rect"])

    # Dibujar virus
    for v in estado["virus_lista"]:
        pygame.draw.rect(superficie, (255, 50, 80), v, border_radius=5)

    # Dibujar balas jugador
    for b in estado["balas_jugador"]:
        pygame.draw.rect(superficie, (0, 255, 200), b["rect"])

    # Dibujar balas enemigas
    for b in estado["balas_enemigos"]:
        pygame.draw.rect(superficie, (255, 50, 50), b["rect"])

    # HUD
    txt_nivel = estado["fuente"].render(f"NIVEL: {estado['nivel_actual']}/3", True, (255, 255, 255))
    superficie.blit(txt_nivel, (20, 20))

    if estado["completado"]:
        txt_win = estado["fuente"].render("¡SISTEMA DESINFECTADO! Presiona ESPACIO...", True, (0, 255, 150))
        rect_w = txt_win.get_rect(center=(estado["ancho"] // 2, estado["alto"] // 2))
        superficie.blit(txt_win, rect_w)

    elif estado["fallado"]:
        txt_fail = estado["fuente"].render("SISTEMA SOBRECARGADO. Presiona R para reiniciar", True, (255, 50, 50))
        rect_f = txt_fail.get_rect(center=(estado["ancho"] // 2, estado["alto"] // 2))
        superficie.blit(txt_fail, rect_f)