#Eva Lizeth Navarro Ramirez
# Código usando AND, OR y NOT

edad = int(input("Ingresa tu edad: "))
tiene_identificacion = input("¿Tienes identificación? (si/no): ")

if edad >= 18 and tiene_identificacion == "si":
    print("Puedes entrar")

if edad < 18 or tiene_identificacion == "no":
    print("No puedes entrar")

if not tiene_identificacion == "si":
    print("Debes traer identificación")