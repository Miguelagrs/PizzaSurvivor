
import pygame
import random
from Perros import Perro
from Gatos import Gato
from Pizza import Pizza
from Repartidor import Repartidor
from Graficos import Graficos
from Sonidos import Sonidos
from PowerUp import PowerUpVida, PowerUpEscudo, PowerUpCajaPizza

#Inicializacion a pygame
pygame.init()

#Crear pantalla
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pizza Survivor") #Nombre del juego

#Graficos
graficos = Graficos()
pygame.display.set_icon(graficos.icono)

#Sonidos
sonidos = Sonidos()
sonidos.reproducir_musica_fondo()

#Repartidor
repartidor = Repartidor(368, 440, graficos.repartidor)

#Pizza proyectil
pizzas = []
ultimo_lanzamiento_pizza = pygame.time.get_ticks()
tiempo_entre_pizzas = 4000
cantidad_proyectiles = 1

#Enemigos
enemigos = []

ultimo_perro_agregado = pygame.time.get_ticks()
tiempo_entre_perros = 3000

ultimo_gato_agregado = pygame.time.get_ticks()
tiempo_entre_gatos = 4000
tiempo_aparicion_gatos = 20000

#Power ups
power_ups = []

ultimo_power_up_vida = pygame.time.get_ticks()
tiempo_entre_power_up_vida = 20000

ultimo_power_up_escudo = pygame.time.get_ticks()
tiempo_entre_power_up_escudo = 25000
duracion_escudo = 5000

siguiente_puntaje_caja_pizza = 5
factor_crecimiento_caja_pizza = 0.25

#Puntaje y tiempo
puntaje = 0
fuente = pygame.font.Font(None, 36)
fuente_grande = pygame.font.Font(None, 72)
tiempo_inicio = pygame.time.get_ticks()

#Puntaje y tiempo
puntaje = 0
fuente = pygame.font.Font(None, 36)
fuente_grande = pygame.font.Font(None, 72)
tiempo_inicio = pygame.time.get_ticks()

#Estado del juego
estado_juego = "jugando"  # "jugando" o "game_over"
tiempo_final = 0


def obtener_posicion_fuera_de_pantalla(ancho_enemigo, alto_enemigo):
    lado = random.choice(["arriba", "abajo", "izquierda", "derecha"])
    margen = 40

    if lado == "arriba":
        x = random.randint(0, 800 - ancho_enemigo)
        y = -alto_enemigo - margen
    elif lado == "abajo":
        x = random.randint(0, 800 - ancho_enemigo)
        y = 600 + margen
    elif lado == "izquierda":
        x = -ancho_enemigo - margen
        y = random.randint(0, 600 - alto_enemigo)
    else:
        x = 800 + margen
        y = random.randint(0, 600 - alto_enemigo)

    return x, y


def obtener_posicion_aleatoria_en_mapa(ancho_objeto, alto_objeto):
    x = random.randint(0, 800 - ancho_objeto)
    y = random.randint(0, 600 - alto_objeto)
    return x, y


def dibujar_vidas():
    for i in range(repartidor.vidas):
        x_corazon = 800 - 40 - (i * 40)
        y_corazon = 10
        pantalla.blit(graficos.corazon, (x_corazon, y_corazon))





def agregar_perro():
    x_nuevo_perro, y_nuevo_perro = obtener_posicion_fuera_de_pantalla(
        Perro.ancho,
        Perro.alto
    )
    enemigos.append(Perro(x_nuevo_perro, y_nuevo_perro, graficos.perro))


def agregar_gato():
    x_nuevo_gato, y_nuevo_gato = obtener_posicion_fuera_de_pantalla(
        Gato.ancho,
        Gato.alto
    )
    enemigos.append(Gato(x_nuevo_gato, y_nuevo_gato, graficos.gato))


def agregar_power_up_vida():
    x, y = obtener_posicion_aleatoria_en_mapa(
        PowerUpVida.ancho,
        PowerUpVida.alto
    )
    power_ups.append(PowerUpVida(x, y, graficos.corazon))


def agregar_power_up_escudo():
    x, y = obtener_posicion_aleatoria_en_mapa(
        PowerUpEscudo.ancho,
        PowerUpEscudo.alto
    )
    power_ups.append(PowerUpEscudo(x, y, graficos.escudo))


def agregar_power_up_caja_pizza():
    x, y = obtener_posicion_aleatoria_en_mapa(
        PowerUpCajaPizza.ancho,
        PowerUpCajaPizza.alto
    )
    power_ups.append(PowerUpCajaPizza(x, y, graficos.caja_pizza))


def obtener_enemigos_ordenados_por_cercania(x_origen, y_origen):
    enemigos_ordenados = sorted(
        enemigos,
        key=lambda enemigo: (x_origen - enemigo.x)**2 + (y_origen - enemigo.y)**2
    )

    return enemigos_ordenados


def lanzar_pizza():
    x_inicio, y_inicio = repartidor.obtener_posicion_disparo()

    enemigos_ordenados = obtener_enemigos_ordenados_por_cercania(x_inicio, y_inicio)

    if len(enemigos_ordenados) == 0:
        return

    cantidad_disparos = min(cantidad_proyectiles, len(enemigos_ordenados))

    for i in range(cantidad_disparos):
        enemigo_objetivo = enemigos_ordenados[i]

        separacion = 12
        offset_y = (i - (cantidad_disparos - 1) / 2) * separacion

        pizza_nueva = Pizza.crear_hacia_objetivo(
            x_inicio,
            y_inicio + offset_y,
            enemigo_objetivo.x,
            enemigo_objetivo.y,
            graficos.pizza
        )

        if pizza_nueva != None:
            pizzas.append(pizza_nueva)

    sonidos.reproducir_disparo()


def mover_pizzas():
    for pizza in pizzas[:]:
        pizza.mover()

        if pizza.esta_fuera_de_pantalla(800, 600):
            pizzas.remove(pizza)


def dibujar_pizzas():
    for pizza in pizzas:
        pizza.dibujar(pantalla)


def mover_enemigos():
    for enemigo_actual in enemigos:
        enemigo_actual.mover_hacia(repartidor.x, repartidor.y)


def dibujar_enemigos():
    for enemigo_actual in enemigos:
        enemigo_actual.dibujar(pantalla)


def dibujar_power_ups():
    for power_up in power_ups:
        power_up.dibujar(pantalla)


def verificar_colision_power_ups(tiempo_actual):
    global power_ups, cantidad_proyectiles

    rect_repartidor = repartidor.obtener_rect()
    power_ups_sobrevivientes = []

    for power_up in power_ups:
        if rect_repartidor.colliderect(power_up.obtener_rect()):
            if isinstance(power_up, PowerUpVida):
                repartidor.recuperar_vida()

            elif isinstance(power_up, PowerUpEscudo):
                repartidor.activar_inmunidad(tiempo_actual, duracion_escudo)

            elif isinstance(power_up, PowerUpCajaPizza):
                cantidad_proyectiles += 1
        else:
            power_ups_sobrevivientes.append(power_up)

    power_ups = power_ups_sobrevivientes


def colision():
    global pizzas, enemigos, puntaje, siguiente_puntaje_caja_pizza
    pizzas_sobrevivientes = []
    enemigos_sobrevivientes = list(enemigos)

    for pizza_actual in pizzas:
        pizza_choco = False

        for enemigo_actual in enemigos_sobrevivientes[:]:
            dx = pizza_actual.x - enemigo_actual.x
            dy = pizza_actual.y - enemigo_actual.y
            distancia = (dx**2 + dy**2)**0.5

            if distancia < 30:
                enemigos_sobrevivientes.remove(enemigo_actual)
                pizza_choco = True
                puntaje += 1
                sonidos.reproducir_golpe()

                if puntaje >= siguiente_puntaje_caja_pizza:
                    agregar_power_up_caja_pizza()
                    siguiente_puntaje_caja_pizza = int(
                        siguiente_puntaje_caja_pizza / factor_crecimiento_caja_pizza
                    )

                break

        if not pizza_choco:
            pizzas_sobrevivientes.append(pizza_actual)

    pizzas = pizzas_sobrevivientes
    enemigos = enemigos_sobrevivientes

def verificar_colision_repartidor(tiempo_actual):
    global estado_juego, tiempo_final

    repartidor.actualizar_inmunidad(tiempo_actual)

    if repartidor.inmune:
        return

    rect_repartidor = repartidor.obtener_rect()

    for enemigo_actual in enemigos:
        rect_enemigo = enemigo_actual.obtener_rect()

        if rect_repartidor.colliderect(rect_enemigo):
            repartidor.recibir_golpe(tiempo_actual)
            sonidos.reproducir_vida_perdida()

            if repartidor.esta_muerto():
                estado_juego = "game_over"
                tiempo_final = tiempo_actual
                repartidor.inmune = False

            break


def obtener_tiempo_transcurrido(tiempo_actual):
    """Retorna el tiempo transcurrido en milisegundos desde el inicio del juego"""
    return tiempo_actual - tiempo_inicio


def dibujar_puntaje():
    texto_puntaje = fuente.render(f"Puntaje: {puntaje}", True, (255, 255, 255))
    pantalla.blit(texto_puntaje, (10, 10))


def formatear_tiempo(milisegundos):
    """Convierte milisegundos a formato M:SS"""
    segundos_totales = milisegundos // 1000
    minutos = segundos_totales // 60
    segundos = segundos_totales % 60
    return f"{minutos}:{segundos:02d}"


def dibujar_cronometro(tiempo_actual):
    """Dibuja el cronómetro centrado en la parte superior de la pantalla"""
    tiempo_transcurrido = obtener_tiempo_transcurrido(tiempo_actual)
    tiempo_formateado = formatear_tiempo(tiempo_transcurrido)

    texto_cronometro = fuente.render(tiempo_formateado, True, (255, 255, 255))
    rect_cronometro = texto_cronometro.get_rect(center=(400, 10))
    pantalla.blit(texto_cronometro, rect_cronometro)


def dibujar_pantalla_fin():
    """Dibuja la pantalla de game over centrada en la pantalla"""
    # Fondo oscuro
    fondo_oscuro = pygame.Surface((800, 600))
    fondo_oscuro.set_alpha(200)
    fondo_oscuro.fill((0, 0, 0))
    pantalla.blit(fondo_oscuro, (0, 0))

    # Texto "GAME OVER"
    texto_game_over = fuente_grande.render("GAME OVER", True, (255, 0, 0))
    rect_game_over = texto_game_over.get_rect(center=(400, 150))
    pantalla.blit(texto_game_over, rect_game_over)

    # Tiempo final
    tiempo_transcurrido = obtener_tiempo_transcurrido(tiempo_final)
    tiempo_formateado = formatear_tiempo(tiempo_transcurrido)
    texto_tiempo = fuente.render(f"Tiempo: {tiempo_formateado}", True, (255, 255, 255))
    rect_tiempo = texto_tiempo.get_rect(center=(400, 280))
    pantalla.blit(texto_tiempo, rect_tiempo)

    # Puntaje final
    texto_puntaje_final = fuente.render(f"Puntaje: {puntaje}", True, (255, 255, 255))
    rect_puntaje_final = texto_puntaje_final.get_rect(center=(400, 350))
    pantalla.blit(texto_puntaje_final, rect_puntaje_final)



agregar_perro()
#Loop del juego
se_ejecuta = True
while se_ejecuta:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        #Loop de movimiento del repartidor
        if estado_juego == "jugando":
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT:
                    repartidor.iniciar_movimiento_izquierda()
                if evento.key == pygame.K_RIGHT:
                    repartidor.iniciar_movimiento_derecha()
                if evento.key == pygame.K_UP:
                    repartidor.iniciar_movimiento_arriba()
                if evento.key == pygame.K_DOWN:
                    repartidor.iniciar_movimiento_abajo()

            if evento.type == pygame.KEYUP:
                if evento.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    repartidor.detener_movimiento_x()
                if evento.key in (pygame.K_UP, pygame.K_DOWN):
                    repartidor.detener_movimiento_y()

    tiempo_actual = pygame.time.get_ticks()

    if estado_juego == "jugando":
        repartidor.mover()
        repartidor.limitar_movimiento(800, 600)

        #Movimiento de los enemigos al repartidor
        mover_enemigos()

        verificar_colision_repartidor(tiempo_actual)

        #Agregar perros automaticamente
        if tiempo_actual - ultimo_perro_agregado >= tiempo_entre_perros:
            agregar_perro()
            ultimo_perro_agregado = tiempo_actual

        #Agregar gatos automaticamente despues de 20 segundos
        if obtener_tiempo_transcurrido(tiempo_actual) >= tiempo_aparicion_gatos:
            if tiempo_actual - ultimo_gato_agregado >= tiempo_entre_gatos:
                agregar_gato()
                ultimo_gato_agregado = tiempo_actual

        #Agregar power up de vida automaticamente
        if tiempo_actual - ultimo_power_up_vida >= tiempo_entre_power_up_vida:
            agregar_power_up_vida()
            ultimo_power_up_vida = tiempo_actual

        #Agregar power up de escudo automaticamente
        if tiempo_actual - ultimo_power_up_escudo >= tiempo_entre_power_up_escudo:
            agregar_power_up_escudo()
            ultimo_power_up_escudo = tiempo_actual

        #Lanzamiento automatico de pizzas
        if tiempo_actual - ultimo_lanzamiento_pizza >= tiempo_entre_pizzas:
            lanzar_pizza()
            ultimo_lanzamiento_pizza = tiempo_actual

        mover_pizzas()
        colision()
        verificar_colision_power_ups(tiempo_actual)

    # Poner fondo
    pantalla.blit(graficos.fondo, (0,0))

    #Poner repartidor, enemigos, pizzas, vidas, power ups y colisiones
    dibujar_power_ups()
    repartidor.dibujar(pantalla)
    dibujar_enemigos()
    dibujar_pizzas()
    dibujar_vidas()
    dibujar_puntaje()

    if estado_juego == "jugando":
        dibujar_cronometro(tiempo_actual)
    else:
        dibujar_pantalla_fin()

    pygame.display.update()


#Cerrar pantalla
pygame.quit()
