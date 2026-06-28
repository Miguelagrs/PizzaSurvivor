import pygame


class Repartidor:
    # imagen_base = pygame.image.load("repartidor.png")
    ancho = 64
    alto = 100
    velocidad = 0.5
    vidas_iniciales = 3
    vidas_maximas = 3
    duracion_inmunidad = 2000

    def __init__(self, x, y, imagen):
        self.x = x
        self.y = y
        self.cambio_x = 0
        self.cambio_y = 0
        self.vidas = Repartidor.vidas_iniciales
        self.inmune = False
        self.tiempo_inicio_inmunidad = 0
        self.imagen = imagen
        self.duracion_inmunidad_actual = Repartidor.duracion_inmunidad

    def mover(self):
        self.x += self.cambio_x
        self.y += self.cambio_y

    def limitar_movimiento(self, ancho_pantalla, alto_pantalla):
        if self.x < 0:
            self.x = 0
        elif self.x > ancho_pantalla - Repartidor.ancho:
            self.x = ancho_pantalla - Repartidor.ancho

        if self.y < 0:
            self.y = 0
        elif self.y > alto_pantalla - Repartidor.alto:
            self.y = alto_pantalla - Repartidor.alto

    def iniciar_movimiento_izquierda(self):
        self.cambio_x = -Repartidor.velocidad

    def iniciar_movimiento_derecha(self):
        self.cambio_x = Repartidor.velocidad

    def iniciar_movimiento_arriba(self):
        self.cambio_y = -Repartidor.velocidad

    def iniciar_movimiento_abajo(self):
        self.cambio_y = Repartidor.velocidad

    def detener_movimiento_x(self):
        self.cambio_x = 0

    def detener_movimiento_y(self):
        self.cambio_y = 0

    def actualizar_inmunidad(self, tiempo_actual):
        if self.inmune:
            if tiempo_actual - self.tiempo_inicio_inmunidad >= Repartidor.duracion_inmunidad:
                self.inmune = False
                self.duracion_inmunidad_actual = Repartidor.duracion_inmunidad

    def activar_inmunidad(self, tiempo_actual, duracion):
        self.inmune = True
        self.tiempo_inicio_inmunidad = tiempo_actual
        self.duracion_inmunidad_actual = duracion

    def recibir_golpe(self, tiempo_actual):        
        if self.vidas > 0:
            self.vidas -= 1

        if self.vidas > 0:
            self.inmune = True
            self.tiempo_inicio_inmunidad = tiempo_actual

    def recuperar_vida(self):
        if self.vidas < Repartidor.vidas_maximas:
            self.vidas += 1
            
    def esta_muerto(self):
        return self.vidas <= 0

    def obtener_rect(self):
        return pygame.Rect(self.x, self.y, Repartidor.ancho, Repartidor.alto)

    def obtener_posicion_disparo(self):
        x_inicio = self.x + 16
        y_inicio = self.y + 34
        return x_inicio, y_inicio

    def dibujar(self, superficie):
        if self.inmune:
            tiempo_actual = pygame.time.get_ticks()

            if (tiempo_actual // 100) % 2 == 0:
                superficie.blit(self.imagen, (self.x, self.y))
        else:
            superficie.blit(self.imagen, (self.x, self.y))
