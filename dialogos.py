import pygame

def crear_sistema_dialogos(ancho_pantalla, alto_pantalla):
    """
    Crea un diccionario que contiene el estado del sistema de diálogos.
    """
    return {
        "ancho": ancho_pantalla,
        "alto": alto_pantalla,
        "fuente": pygame.font.Font(None, 28),
        "activo": False,
        "lineas": [],
        "indice_linea": 0,
        "nombre_hablante": ""
    }

def iniciar_dialogo(dialogos, nombre, lista_lineas):
    """
    Activa la ventana de diálogo y carga la lista de frases.
    """
    dialogos["nombre_hablante"] = nombre
    dialogos["lineas"] = lista_lineas
    dialogos["indice_linea"] = 0
    dialogos["activo"] = True

def siguiente_linea(dialogos):
    """
    Avanza a la siguiente línea del diálogo.
    Si llega al final de la lista, desactiva la caja de diálogo.
    """
    if dialogos["activo"]:
        dialogos["indice_linea"] += 1
        if dialogos["indice_linea"] >= len(dialogos["lineas"]):
            dialogos["activo"] = False

def dibujar_dialogo(dialogos, superficie):
    """
    Dibuja la caja de diálogo y el texto en pantalla.
    """
    if not dialogos["activo"]:
        return

    # Dibujar la caja del cuadro de diálogo en la parte inferior
    ancho = dialogos["ancho"]
    alto = dialogos["alto"]
    caja_rect = pygame.Rect(40, alto - 140, ancho - 80, 110)
    
    pygame.draw.rect(superficie, (15, 15, 30), caja_rect, border_radius=8)
    pygame.draw.rect(superficie, (0, 255, 200), caja_rect, 2, border_radius=8)

    # Dibujar el nombre del hablante
    texto_nombre = dialogos["fuente"].render(f"[{dialogos['nombre_hablante']}]", True, (0, 255, 200))
    superficie.blit(texto_nombre, (60, alto - 130))

    # Dibujar la línea de texto actual
    linea_actual = dialogos["lineas"][dialogos["indice_linea"]]
    texto_contenido = dialogos["fuente"].render(linea_actual, True, (255, 255, 255))
    superficie.blit(texto_contenido, (60, alto - 95))

    # Indicador para presionar ESPACIO
    texto_continuar = dialogos["fuente"].render("[ESPACIO] Continuar...", True, (150, 150, 150))
    superficie.blit(texto_continuar, (ancho - 240, alto - 55))