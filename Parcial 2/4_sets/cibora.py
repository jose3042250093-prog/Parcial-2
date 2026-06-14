import turtle
import time
import random

# Configuración de la pantalla
window = turtle.Screen()
window.title("Juego de la Viborita")
window.bgcolor("black")
window.setup(width=600, height=600)
window.tracer(0)

# Cabeza de la serpiente
cabeza = turtle.Turtle()
cabeza.speed(0)
cabeza.shape("square")
cabeza.color("white")
cabeza.penup()
cabeza.goto(0, 0)
cabeza.direction = "stop"

# Comida
comida = turtle.Turtle()
comida.speed(0)
comida.shape("circle")
comida.color("red")
comida.penup()
comida.goto(0, 100)

cuerpo = []

# Funciones de movimiento
def arriba(): cabeza.direction = "up"
def abajo(): cabeza.direction = "down"
def izquierda(): cabeza.direction = "left"
def derecha(): cabeza.direction = "right"

def mover():
    if cabeza.direction == "up": cabeza.sety(cabeza.ycor() + 20)
    if cabeza.direction == "down": cabeza.sety(cabeza.ycor() - 20)
    if cabeza.direction == "left": cabeza.setx(cabeza.xcor() - 20)
    if cabeza.direction == "right": cabeza.setx(cabeza.xcor() + 20)

# Controles
window.listen()
window.onkeypress(arriba, "Up")
window.onkeypress(abajo, "Down")
window.onkeypress(izquierda, "Left")
window.onkeypress(derecha, "Right")

# Bucle principal
while True:
    window.update()

    # Colisiones con bordes
    if cabeza.xcor() > 290 or cabeza.xcor() < -290 or cabeza.ycor() > 290 or cabeza.ycor() < -290:
        time.sleep(1)
        cabeza.goto(0, 0)
        cabeza.direction = "stop"
        for segmento in cuerpo: segmento.goto(1000, 1000)
        cuerpo.clear()

    # Comer
    if cabeza.distance(comida) < 20:
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        comida.goto(x, y)
        nuevo_segmento = turtle.Turtle()
        nuevo_segmento.speed(0)
        nuevo_segmento.shape("square")
        nuevo_segmento.color("grey")
        nuevo_segmento.penup()
        cuerpo.append(nuevo_segmento)

    # Mover el cuerpo
    for i in range(len(cuerpo) - 1, 0, -1):
        x = cuerpo[i-1].xcor()
        y = cuerpo[i-1].ycor()
        cuerpo[i].goto(x, y)
    if len(cuerpo) > 0:
        cuerpo[0].goto(cabeza.xcor(), cabeza.ycor())

    mover()
    time.sleep(0.1)