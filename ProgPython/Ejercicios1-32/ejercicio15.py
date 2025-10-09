#Imagina que acabas de abrir una nueva cuenta de ahorros que te ofrece el 4% de interés
#al año. Estos ahorros debido a intereses, que no se cobran hasta finales de año, se te añaden
#al balance final de tu cuenta de ahorros. Escribir un programa que comience leyendo la
#cantidad de dinero depositada en la cuenta de ahorros, introducida por el usuario. Después
#el programa debe calcular y mostrar por pantalla la cantidad de ahorros tras el primer,
#segundo y tercer años. Redondear cada cantidad a dos decimales. 

capital = float(input("Introduce la cantidad de dinero que desea depositar: "))

interes = 0.04 
interes_año1 = capital * (1 + interes)
interes_año2 = interes_año1 * (1 + interes)
interes_año3 = interes_año2 * (1 + interes)

print("El dinero que tendria el primer año seria:", round(interes_año1, 2))
print("El dinero que tendria el primer año seria:", round(interes_año2, 2))
print("El dinero que tendria el primer año seria:", round(interes_año3, 2))

