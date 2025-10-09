a= int(input("Introduce el lado a: "))
b= int(input("Introduce el lado b: "))
c= int(input("Introduce el lado c: "))

s= (a+b+c)/2

area = (s*(s-a)*(s-b)*(s-c))**0,5

if area == 0:
    print("No hay solucion para este triangulo")
else: 
    print(f"El area del triangulo es", {area})
