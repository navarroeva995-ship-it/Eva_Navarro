#Eva Lizeth Navarro Ramirez
import turtle

pantalla = turtle.Screen()
pantalla.bgcolor("black")

flor = turtle.Turtle()
flor.speed(0)
flor.color("pink")

# Pétalos
for i in range(36):
    flor.circle(100, 60)
    flor.left(120)
    flor.circle(100, 60)
    flor.left(10)

# Centro de la flor
flor.penup()
flor.goto(0, -20)
flor.pendown()
flor.color("yellow")
flor.begin_fill()
flor.circle(20)
flor.end_fill()

pantalla.mainloop()