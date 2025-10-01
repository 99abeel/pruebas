#Escribe un programa para pedirle al usuario las horas de trabajo y el precio por hora y
#calcule el importe total del servicio.
#Horas de trabajo: 6
#Coste por hora: 10
#Importe total: 60 

Trabajo = int(input("Indique cuantas horas a trabajado: "))

Coste = int(input("Indique cuanto le pagan por hora: "))

Importe = Trabajo * Coste

print("Has cobrado un total de", Importe, "€.")