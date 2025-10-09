#include <stdio.h>

int main() {
    int num;

    // Se pide al usuario un numero entre el 1 y el 10
    printf("Introduce un número entre 1 y 10: ");
    scanf("%d", &num);

    // Se comprueba que esté en el rango que hemos pedido
    if (num < 1 || num > 10) {
        printf("El numero esta fuera del rango.\n");
    } else {
        printf("Tabla de cuadrados desde 1 hasta %d:\n", num);

        for (int i = 1; i <= num; i++) {
            printf("%d ^2 = %d\n", i, i * i);
        }
    }

    return 0;
}
