# Suponiendo que se han ejecutado las siguientes sentencias de asignación:
#ancho = 17
#alto = 12.0
#Para cada una de las expresiones siguientes, intenta adivinar el valor de la expresión y su
#tipo sin ejecutarlas en el intérprete:
#1. ancho / 2
#2. ancho // 2
#3. alto / 3
#4. 1 + 2 * 5
#Cuando termines comprueba con el intérprete si has acertado. 

# 1. El primero da con decimales por lo que sera un valor float
# 2. El segundo como esta la operacion // solo se coge la parte entera por lo que sera un int
# 3. El tercero sera un int porque da exacta esa division
# 4. El cuarto sale exacto porque no hay una division, entonces tendra valor int

ancho = 17
alto = 12.0

op1 = ancho / 2
op2 = ancho // 2 
op3 = alto / 3
op4 = 1 + 2 * 5

print("1.", op1, "| 2.", op2, "| 3.", op3, "| 4.", op4)