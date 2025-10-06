# Escribe un programa que pida el importe sin IVA de un artículo y el tipo de IVA a aplicar
# y calcule e imprima por pantalla el precio final del artículo.

precio = int(input("Introduce el precio del producto: "))

tipo_iva = float(input("Introduce el porcentaje de IVA: "))

iva = precio * (tipo_iva / 100)
precio_final = precio + iva 

print("El precio del producto con iba es", precio_final)








