# Dibuja un ordinograma de un programa que lea 100 números no nulos y luego muestre un
# mensaje de si ha leído algún número negativo o no.
numero = 0
negativos = False

numero = int(input ("Escribe un numero: "))

for i in range (0, 5):
    if (numero < 0):
        negativos = True

    if(negativos==True):
        print("Existen numeros negativos")
    else:
        print("No hay numeros negativos")