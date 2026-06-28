from Enemigos import Enemigo


class Gato(Enemigo):
    ancho = 42
    alto = 50
    velocidad = 0.2

    def __init__(self, x, y, imagen):
        super().__init__(
            x,
            y,
            imagen,
            Gato.ancho,
            Gato.alto,
            Gato.velocidad
        )
