#include <stdio.h>

int main() {
    float nota;

    // Se pone para pedir una nota al usuario
    printf("Introduce una nota del 0 al 10: ");
    scanf("%f", &nota);

    // comprobamos con el if que la nota puesta está entre el 0 y el 10
    if (nota < 0 || nota > 10) {
        printf("Nota fuera de rango.\n");
    } 
    // y clasificamos segun la nota que sea
    else if (nota < 5) {
        printf("Insuficiente\n");
    } 
    else if (nota < 6) {
        printf("Suficiente\n");
    } 
    else if (nota < 7) {
        printf("Bien\n");
    } 
    else if (nota < 9) {
        printf("Notable\n");
    } 
    else {
        printf("Sobresaliente\n");
    }

    return 0;
}
