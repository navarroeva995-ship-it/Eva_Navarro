#Eva Lizeth Navarro Ramirez
calificacion1 = float(input("Ingresa la primera calificación: "))
calificacion2 = float(input("Ingresa la segunda calificación: "))
calificacion3 = float(input("Ingresa la tercera calificación: "))

promedio = (calificacion1 + calificacion2 + calificacion3) / 3

print("Tu promedio es:", promedio)

if promedio >= 6:
    print("Aprobaste")
else:
    print("Reprobaste")