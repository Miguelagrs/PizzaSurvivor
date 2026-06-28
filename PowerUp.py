import pygame


class PowerUp:
    ancho = 32
    alto = 32

    def __init__(self, x, y, imagen):
        self.x = x
        self.y = y
        self.imagen = imagen

    def dibujar(self, superficie):
        superficie.blit(self.imagen, (self.x, self.y))

    def obtener_rect(self):
        return pygame.Rect(self.x, self.y, self.ancho, self.alto)


class PowerUpVida(PowerUp):
    def __init__(self, x, y, imagen):
        super().__init__(x, y, imagen)


class PowerUpEscudo(PowerUp):
    def __init__(self, x, y, imagen):
        super().__init__(x, y, imagen)


class PowerUpCajaPizza(PowerUp):
    def __init__(self, x, y, imagen):
        super().__init__(x, y, imagen)
