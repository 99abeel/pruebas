N = int(input ("Escribe un numero: "))

factorial = 1
while (N>0):
    factorial = factorial * N
    N = N - 1 

print("Resultado: ", factorial)