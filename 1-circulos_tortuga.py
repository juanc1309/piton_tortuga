import turtle

ventana = turtle.Screen()
ventana.bgcolor("black")
tortuga = turtle.Turtle()
tortuga.width(1)
tortuga.speed(0)
tortuga.hideturtle()
tortuga.pencolor("red")
circulos = 300

for i in range(circulos):
    tortuga.circle(i * 2)
    tortuga.right(10)
turtle.done()