#Problema 1 divide y venceras

import random
 
def llenar_fila(fila: list, ini: int, fin: int) -> None:
    if ini == fin:
        fila[ini] = random.randint(99, 999)
        return
    mid = (ini + fin) // 2
    llenar_fila(fila, ini, mid)
    llenar_fila(fila, mid + 1, fin)
 
def llenar_matriz(matriz: list, fi: int, ff: int, n: int) -> None:
    if fi == ff:
        llenar_fila(matriz[fi], 0, n - 1)
        return
    mid = (fi + ff) // 2
    llenar_matriz(matriz, fi, mid, n)
    llenar_matriz(matriz, mid + 1, ff, n)
 
def contar_fila(fila: list, ini: int, fin: int) -> int:
    if ini == fin:
        v = fila[ini]
        return 1 if v % 5 == 0 or v % 7 == 0 else 0
    mid = (ini + fin) // 2
    return contar_fila(fila, ini, mid) + contar_fila(fila, mid + 1, fin)
 
def contar_matriz(matriz: list, fi: int, ff: int, n: int) -> int:
    if fi == ff:
        return contar_fila(matriz[fi], 0, n - 1)
    mid = (fi + ff) // 2
    return contar_matriz(matriz, fi, mid, n) + contar_matriz(matriz, mid + 1, ff, n)
 
def mostrar(matriz: list, n: int) -> None:
    borde = "+" + ("-----+" * n)
    print(borde)
    for fila in matriz:
        print("|" + "".join(f" {num:3d} |" for num in fila))
        print(borde)
 
def main():
    while True:
        try:
            n = int(input("Tamaño N de la matriz (N x N): "))
            if n > 0:
                break
            print("Debe ser mayor a 0.")
        except ValueError:
            print("Ingrese un entero válido.")
 
    matriz = [[0] * n for _ in range(n)]
    llenar_matriz(matriz, 0, n - 1, n)
 
    print(f"\nMatriz {n}x{n}:")
    mostrar(matriz, n)
 
    total = contar_matriz(matriz, 0, n - 1, n)
    print(f"\nMúltiplos de 5 o 7: {total} / {n * n}")
 
if __name__ == "__main__":
    main()