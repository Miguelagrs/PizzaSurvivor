import pygame


#Enemigos
class Enemigo:
    def __init__(self, x, y, imagen, ancho, alto, velocidad):
        self.x = x
        self.y = y
        self.imagen = imagen
        self.ancho = ancho
        self.alto = alto
        self.velocidad = velocidad

    def mover_hacia(self, x_objetivo, y_objetivo):
        dx = x_objetivo - self.x
        dy = y_objetivo - self.y
        distancia = (dx**2 + dy**2)**0.5

        if distancia > 0:
            self.x += (dx / distancia) * self.velocidad
            self.y += (dy / distancia) * self.velocidad

    def dibujar(self, superficie):
        superficie.blit(self.imagen, (self.x, self.y))

    def obtener_rect(self):
        return pygame.Rect(self.x, self.y, self.ancho, self.alto)

