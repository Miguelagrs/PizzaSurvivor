from Enemigos import Enemigo


class Perro(Enemigo):
    ancho = 54
    alto = 64
    velocidad = 0.15

    def __init__(self, x, y, imagen):
        super().__init__(
            x,
            y,
            imagen,
            Perro.ancho,
            Perro.alto,
            Perro.velocidad
        )
