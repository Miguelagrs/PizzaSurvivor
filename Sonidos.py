import pygame


class Sonidos:
    def __init__(self):
        pygame.mixer.init()

        self.musica_fondo = pygame.mixer.Sound("MusicaFondo.mp3")
        self.musica_fondo.set_volume(0.3)

        self.disparo = pygame.mixer.Sound("disparo.mp3")
        self.disparo.set_volume(0.7)

        self.golpe = pygame.mixer.Sound("golpe.mp3")
        self.golpe.set_volume(0.7)

        self.vida_perdida = pygame.mixer.Sound("vida_perdida.mp3")
        self.vida_perdida.set_volume(0.7)

    def reproducir_musica_fondo(self):
        self.musica_fondo.play(-1)

    def reproducir_disparo(self):
        self.disparo.play()

    def reproducir_golpe(self):
        self.golpe.play()

    def reproducir_vida_perdida(self):
        self.vida_perdida.play()
