"""Método de Newton-Raphson con derivada numérica para f(x) = 2x⁶ - 10x⁵ - 12x⁴."""
import matplotlib.pyplot as plt
import numpy as np


def f(x):
    return 2 * x**6 - 10 * x**5 - 12 * x**4


def derivada(x, h=1e-6):
    return (f(x + h) - f(x)) / h


def newton(x, tolerancia=1e-9, max_iter=100):
    for i in range(1, max_iter + 1):
        x_nuevo = x - f(x) / derivada(x)
        if abs(x_nuevo - x) < tolerancia:
            return x_nuevo, i, True
        x = x_nuevo
    return x, max_iter, False


if __name__ == "__main__":
    x0 = float(input("Ingrese el valor inicial x0: "))
    raiz, iteraciones, convergio = newton(x0)
    print("Raíz:", raiz)
    print("Iteraciones:", iteraciones)
    if not convergio:
        print("No se alcanzó la tolerancia: cerca de una raíz múltiple (como x = 0) "
              "Newton converge lentamente.")

    x = np.linspace(-10, 10, 1000)
    plt.plot(x, f(x), color="purple", label="f(x)")
    plt.plot(raiz, f(raiz), "go", label="Raíz encontrada")
    plt.xlim(-2, 7)
    plt.ylim(-5, 5)
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("Método de Newton-Raphson")
    plt.legend()
    plt.grid()
    plt.show()
