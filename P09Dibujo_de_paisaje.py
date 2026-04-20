#Eva Lizeth Navarro Ramirez
import turtle

pantalla = turtle.Screen()
pantalla.bgcolor("skyblue")

lapiz = turtle.Turtle()
lapiz.speed(0)
lapiz.width(3)

# Sol
lapiz.penup()
lapiz.goto(200, 150)
lapiz.pendown()
lapiz.color("yellow")
lapiz.begin_fill()
lapiz.circle(40)
lapiz.end_fill()

# Césped
lapiz.penup()
lapiz.goto(-400, -100)
lapiz.pendown()
lapiz.color("green")
lapiz.begin_fill()
for i in range(2):
    lapiz.forward(800)
    lapiz.right(90)
    lapiz.forward(300)
    lapiz.right(90)
lapiz.end_fill()

# Tronco del árbol
lapiz.penup()
lapiz.goto(-50, -100)
lapiz.pendown()
lapiz.color("brown")
lapiz.begin_fill()
for i in range(2):
    lapiz.forward(40)
    lapiz.left(90)
    lapiz.forward(100)
    lapiz.left(90)
lapiz.end_fill()

# Copa del árbol
lapiz.penup()
lapiz.goto(-80, 20)
lapiz.pendown()
lapiz.color("darkgreen")
lapiz.begin_fill()
lapiz.circle(50)
lapiz.end_fill()

lapiz.penup()
lapiz.goto(0, 40)
lapiz.pendown()
lapiz.begin_fill()
lapiz.circle(50)
lapiz.end_fill()

lapiz.penup()
lapiz.goto(-40, 70)
lapiz.pendown()
lapiz.begin_fill()
lapiz.circle(50)
lapiz.end_fill()

pantalla.mainloop()
