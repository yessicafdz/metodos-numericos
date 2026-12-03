"""Interpolación polinomial de Lagrange sobre 11 puntos tabulados."""
import matplotlib.pyplot as plt
import numpy as np

x_datos = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y_datos = [0, 0.8414, 0.9093, 0.1411, -0.7568, 0.0872, 0.1045, 0.1219, 0.1392, 0.1564, 0.1736]


def lagrange(x0, x, y):
    n = len(x)
    suma = 0
    for k in range(n):
        producto = 1
        for j in range(n):
            if k != j:
                producto = producto * (x0 - x[j]) / (x[k] - x[j])
        suma = suma + producto * y[k]
    return suma


if __name__ == "__main__":
    x0 = float(input("Valor de x a interpolar: "))
    valor = lagrange(x0, x_datos, y_datos)
    print(f"P({x0}) = {valor}")

    xs = np.linspace(0, 10, 1000)
    plt.plot(xs, lagrange(xs, x_datos, y_datos), label="Polinomio de Lagrange")
    plt.plot(x_datos, y_datos, "o", color="grey", label="Datos")
    plt.plot(x0, valor, "or", label="Punto interpolado")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Interpolación de Lagrange")
    plt.legend()
    plt.grid()
    plt.show()
