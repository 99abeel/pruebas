num1 = float(input("Introduce un numero: "))
num2 = float(input("Introduce otro numero: "))

suma = num1 + num2
resta = num1 - num2
multiplicacion = num1 * num2
if num1 == 0:
    print("Division: Error, el primer numero no puede ser 0 y ser dividido.")
    division = None

else:
    division = num1 / num2
    print("Division: ", division) 


print("Suma: ", suma, "Resta: ", resta, "multiplicacion: ", multiplicacion)