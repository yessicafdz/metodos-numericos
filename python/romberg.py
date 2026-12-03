"""Extrapolación de Richardson (Romberg) a partir de dos reglas del trapecio."""
import matplotlib.pyplot as plt
import numpy as np

from trapecio import trapecio


def f(x):
    return x**2
    # Otras funciones de prueba:
    # return np.sqrt(16 - x**2)   # en [-4, 4]
    # return np.sin(x)            # en [0, π]


def romberg(f, a, b, n1, n2):
    """Combina trapecios con n1 y n2 subintervalos (n2 > n1)."""
    h1, h2 = (b - a) / n1, (b - a) / n2
    I1 = trapecio(f, a, b, n1)
    I2 = trapecio(f, a, b, n2)
    return I2 + (I2 - I1) / ((h1 / h2) ** 2 - 1)


if __name__ == "__main__":
    a, b = 2, 7
    n1 = int(input("Número de subintervalos 1: "))
    n2 = int(input("Número de subintervalos 2 (mayor que el 1): "))
    print("Integral aproximada:", romberg(f, a, b, n1, n2))

    x = np.linspace(a, b, 1000)
    plt.plot(x, f(x), "-r")
    plt.fill_between(x, f(x), color="grey", alpha=0.5)
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("Método de Romberg")
    plt.grid()
    plt.show()
