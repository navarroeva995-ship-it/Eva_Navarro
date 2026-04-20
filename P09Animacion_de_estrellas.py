#Eva Lizeth Navarro Ramirez
import turtle
import random

pantalla = turtle.Screen()
pantalla.bgcolor("black")
pantalla.title("Estrellas Animadas")

estrella = turtle.Turtle()
estrella.speed(0)
estrella.hideturtle()

colores = ["yellow", "white", "lightblue", "pink", "orange"]

for i in range(100):
    x = random.randint(-300, 300)
    y = random.randint(-200, 200)
    tamaño = random.randint(10, 30)

    estrella.penup()
    estrella.goto(x, y)
    estrella.pendown()
    estrella.color(random.choice(colores))

    for j in range(5):
        estrella.forward(tamaño)
        estrella.right(144)

pantalla.mainloop()