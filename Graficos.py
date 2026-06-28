import pygame


class Graficos:
    def __init__(self):
        self.icono = pygame.image.load("logo.png")

        self.fondo = pygame.image.load("fondo.png")
        self.fondo = pygame.transform.scale(self.fondo, (800, 600))

        self.repartidor = pygame.image.load("repartidor.png")
        self.repartidor = pygame.transform.scale(self.repartidor, (64, 100))

        self.corazon = pygame.image.load("corazon.png")
        self.corazon = pygame.transform.scale(self.corazon, (32, 32))

        self.pizza = pygame.image.load("pizza.png")
        self.pizza = pygame.transform.scale(self.pizza, (32, 32))

        self.perro = pygame.image.load("perro.png")
        self.perro = pygame.transform.scale(self.perro, (54, 64))

        self.gato = pygame.image.load("gato.png")
        self.gato = pygame.transform.scale(self.gato, (42, 50))

        self.escudo = pygame.image.load("escudo.png")
        self.escudo = pygame.transform.scale(self.escudo, (32, 32))

        self.caja_pizza = pygame.image.load("caja_pizza.png")
        self.caja_pizza = pygame.transform.scale(self.caja_pizza, (32, 32))
