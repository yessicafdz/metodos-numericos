"""
Polinomio interpolador único: resuelve el sistema de Vandermonde para
obtener los coeficientes del polinomio que pasa por todos los puntos.
"""
import numpy as np

def interpolador_unico(x_datos, y_datos):
    n = len(x_datos)
    matriz_A = np.zeros((n, n))
    for i in range(n):
        matriz_A[:, i] = x_datos ** i
    coeficientes = np.linalg.inv(matriz_A).dot(y_datos)
    return coeficientes

def polinomio_interpolacion(coeficientes):
    n = len(coeficientes)
    polinomio = ""
    for i in range(n):
        polinomio += f"{coeficientes[i]}x^{i}"
        if i < n - 1:
            polinomio += " + "
    return polinomio

# Datos de ejemplo
x_datos = np.array([1, 2, 3, 4, 5])
y_datos = np.array([2, 3, 5, 7, 11])

# Interpolación
coeficientes = interpolador_unico(x_datos, y_datos)

# Imprimir la matriz x
print("Matriz x:")
print(x_datos)

# Imprimir la inversa de la matriz de Vandermonde
matriz_A = np.vander(x_datos, increasing=True)
print("\nMatriz de Vandermonde:")
print(matriz_A)
print("\nSu inversa:")
print(np.linalg.inv(matriz_A))

# Imprimir la solución en forma de polinomio e interpolación
print("\nSolución en forma de polinomio de interpolación:")
print(polinomio_interpolacion(coeficientes))
