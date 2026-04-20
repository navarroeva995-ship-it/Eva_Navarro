#Eva Lizeth Navarro Ramirez
import tkinter as tk

ventana = tk.Tk()
ventana.title("Pelota en movimiento")

canvas = tk.Canvas(ventana, width=400, height=300, bg="white")
canvas.pack()

pelota = canvas.create_oval(10, 130, 50, 170, fill="blue")

dx = 3

def mover():
    global dx
    canvas.move(pelota, dx, 0)
    posicion = canvas.coords(pelota)

    if posicion[2] >= 400 or posicion[0] <= 0:
        dx = -dx

    ventana.after(20, mover)

mover()
ventana.mainloop()