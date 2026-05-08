import turtle

ventana = turtle.Screen()
ventana.bgcolor("white")

lineas = turtle.Turtle()
lineas.color("black")
lineas.speed(0)

circulos= turtle.Turtle()
circulos.speed(0)
circulos.color("black")

circulos.penup()
circulos.goto(0, 100)
circulos.pendown()
circulos.circle(40)

lineas.penup()
lineas.goto(0, 100)
lineas.pendown()
lineas.goto(0, 20)

lineas.penup()
lineas.goto(0, 60)
lineas.pendown()
lineas.goto(-60, 60)

lineas.penup()
lineas.goto(0, 60)
lineas.pendown()
lineas.goto(60, 60)

lineas.penup()
lineas.goto(0, 20)
lineas.pendown()
lineas.goto(-30, -40)

lineas.penup()
lineas.goto(0, 20)
lineas.pendown()
lineas.goto(30, -40)

turtle.done()