import pygame

#CONFIGURACIONES DE LA PANTALLA
ANCHO = 800
ALTO = 600
FPS = 60

#COLORES REUTILIZABLES (RGB)
COLOR_FONDO = (20, 20, 35)
COLOR_TEXTO = (255, 255, 255)
COLOR_CAJA = (15, 15, 30)
COLOR_BORDE = (0, 255, 200)

#DIÁLOGOS DEL JUEGO (Diccionario)
DIALOGOS_GAME = {
    "KERNEL_01": [
        "¡Hola, jugador!",
        "Soy KERNEL-01. El sistema colapsó por el virus OMEGA.",
        "Accede a la Terminal de la Misión 1 para limpiar el cortafuegos."
    ],
    "ARCHIVE_BIT": [
        "Bzzzt... mis registros guardan partes del código de acceso.",
        "Pista 1: Hubo 1 procesador sobreviviente.",
        "Pista 2: El proyecto finalizó en el año 2030 (usa el último dígito: 0).",
        "Revisa la Terminal B para la fecha exacta del desastre."
    ],
    "TERMINAL_B": [
        "[REGISTRO DE SEGURIDAD - 12/10]",
        "ALERTA: Infección masiva el día 12.",
        "Código compilado de acceso: 1 - 0 - 1 - 2."
    ]
}