#include <stdio.h>

int main() {
    float valor, suma = 0.0f;

    printf("Introduce números reales positivos para sumar (0 para terminar):\n");

    // Con el while hacemos un bucle infinito para que se pare cuando se escriba un 0
    while (1) {
        printf("Escribe un numero: ");
        scanf("%f", &valor);

        // Si el numero que se pone es 0, salimos del bucle y terminamos la suma
        if (valor == 0) {
            break;
        } 
        // Solo se suma números positivos
        else if (valor > 0) {
            suma += valor;
        } 
        // Si el número es negativo, se avisa de que no se puede
        else {
            printf("Solo se suman numeros positivos.\n");
        }
    }

    // Mostramos el resultado con 2 decimales
    printf("Suma total de numeros positivos: %.2f\n", suma);

    return 0;
}
