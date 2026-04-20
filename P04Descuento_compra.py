#Eva Lizeth Navarro Ramirez
compra = float(input("Ingresa el total de la compra: "))

if compra > 500 and compra <= 5000:
    descuento = compra * 0.10
    total = compra - descuento
    print("Tienes un descuento de:", descuento)
    print("Total a pagar:", total)
else:
    print("No tienes descuento")