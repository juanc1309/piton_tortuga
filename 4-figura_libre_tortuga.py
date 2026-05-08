import tkinter
import turtle


GIF = "perro-bailando.gif"
PASO = 20

ventana = turtle.Screen()
ventana.bgcolor("white")
ventana.setup(width=800, height=500)

canvas = ventana.getcanvas()

fotogramas = []
indice = 0

while True:
    try:
        fotograma = tkinter.PhotoImage(
            file=GIF,
            format=f"gif -index {indice}",
        )
        fotogramas.append(fotograma)
        indice += 1
    except tkinter.TclError:
        break

if len(fotogramas) == 0:
    raise FileNotFoundError(
        "Guarda un GIF llamado 'perro-bailando.gif' en la misma carpeta del programa."
    )

fotograma_actual = [0]

personaje = canvas.create_image(0, 0, image=fotogramas[fotograma_actual[0]])

ventana.listen()

ventana.onkeypress(
    lambda: (
        canvas.move(personaje, -PASO, 0),
        fotograma_actual.__setitem__(
            0,
            (fotograma_actual[0] + 1) % len(fotogramas),
        ),
        canvas.itemconfig(personaje, image=fotogramas[fotograma_actual[0]]),
        ventana.update(),
    ),
    "Left",
)

ventana.onkeypress(
    lambda: (
        canvas.move(personaje, PASO, 0),
        fotograma_actual.__setitem__(
            0,
            (fotograma_actual[0] + 1) % len(fotogramas),
        ),
        canvas.itemconfig(personaje, image=fotogramas[fotograma_actual[0]]),
        ventana.update(),
    ),
    "Right",
)

turtle.done()