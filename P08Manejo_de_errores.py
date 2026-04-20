#Eva Lizeth Navarro Ramirez
try:
    numero1 = int(input("Ingresa un número: "))
    numero2 = int(input("Ingresa otro número: "))
    
    resultado = numero1 / numero2
    
    print("El resultado es:", resultado)

except ZeroDivisionError:
    print("No se puede dividir entre cero")

except ValueError:
    print("Debes ingresar solo números")