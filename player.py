import pygame

def crear_jugadora(x, y):
    """
    Crea una estructura de datos (diccionario) para representar a la jugadora.
    Esto evita usar clases complejas.
    """
    try:
        imagen = pygame.image.load('assets/sprites/cientifica.png').convert_alpha()
        imagen = pygame.transform.scale(imagen, (40, 50))
    except Exception:
        # Si no se encuentra la imagen, se genera un rectángulo azul de respaldo
        imagen = pygame.Surface((40, 50))
        imagen.fill((0, 200, 255))

    rectangulo = imagen.get_rect(center=(x, y))
    
    return {
        "imagen": imagen,
        "rect": rectangulo,
        "velocidad": 4,
        "corazones": 6
    }

def mover_jugadora(jugadora, teclas, ancho_pantalla, alto_pantalla):
    """
    Mueve el rectángulo de la jugadora según las teclas presionadas
    y valida los bordes de la pantalla con condicionales simples.
    """
    dx = 0
    dy = 0

    if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
        dx -= 1
    if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
        dx += 1
    if teclas[pygame.K_w] or teclas[pygame.K_UP]:
        dy -= 1
    if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
        dy += 1

    # Aplicar el movimiento según la velocidad
    jugadora["rect"].x += dx * jugadora["velocidad"]
    jugadora["rect"].y += dy * jugadora["velocidad"]

    # Limitar el movimiento dentro de la pantalla (Prueba de bordes)
    if jugadora["rect"].left < 0:
        jugadora["rect"].left = 0
    if jugadora["rect"].right > ancho_pantalla:
        jugadora["rect"].right = ancho_pantalla
    if jugadora["rect"].top < 0:
        jugadora["rect"].top = 0
    if jugadora["rect"].bottom > alto_pantalla:
        jugadora["rect"].bottom = alto_pantalla

def crear_objeto_mapa(x, y, ruta_sprite, ancho=50, alto=50):
    """
    Función auxiliar para crear NPCs y Consolas/Terminales interactivas.
    """
    try:
        imagen = pygame.image.load(ruta_sprite).convert_alpha()
        imagen = pygame.transform.scale(imagen, (ancho, alto))
    except Exception:
        imagen = pygame.Surface((ancho, alto))
        imagen.fill((200, 200, 0)) # Respaldo en color amarillo

    rectangulo = imagen.get_rect(topleft=(x, y))

    return {
        "imagen": imagen,
        "rect": rectangulo
    }