class Pizza:
    ancho = 32
    alto = 32
    velocidad = 3
    ancho = 32
    alto = 32
    velocidad = 3

    def __init__(self, x, y, velocidad_x, velocidad_y, imagen):
        self.x = x
        self.y = y
        self.velocidad_x = velocidad_x
        self.velocidad_y = velocidad_y
        self.imagen = imagen

    def mover(self):
        self.x += self.velocidad_x
        self.y += self.velocidad_y

    def esta_fuera_de_pantalla(self, ancho_pantalla, alto_pantalla):
        return (
            self.x < -Pizza.ancho
            or self.x > ancho_pantalla
            or self.y < -Pizza.alto
            or self.y > alto_pantalla
        )

    def dibujar(self, superficie):
        superficie.blit(self.imagen, (self.x, self.y))

    @staticmethod
    def crear_hacia_objetivo(x_inicio, y_inicio, x_objetivo, y_objetivo, imagen):
        dx = x_objetivo - x_inicio
        dy = y_objetivo - y_inicio
        distancia = (dx**2 + dy**2)**0.5

        if distancia == 0:
            return None

        velocidad_x = (dx / distancia) * Pizza.velocidad
        velocidad_y = (dy / distancia) * Pizza.velocidad

        return Pizza(x_inicio, y_inicio, velocidad_x, velocidad_y, imagen)
