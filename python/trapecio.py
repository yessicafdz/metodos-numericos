"""Regla del trapecio compuesta. Ejemplo: área de un semicírculo de radio 4 (= 8π)."""
import matplotlib.pyplot as plt
import numpy as np


def f(x):
    return np.sqrt(16 - x**2)


def trapecio(f, a, b, n):
    """Integral de f en [a, b] con n subintervalos."""
    h = (b - a) / n
    suma = 0.5 * (f(a) + f(b))
    for k in range(1, n):
        suma += f(a + k * h)
    return suma * h


if __name__ == "__main__":
    a, b, n = -4, 4, 1000
    resultado = trapecio(f, a, b, n)
    print(f"Integral aproximada: {resultado:.6f}   (valor exacto 8π = {8 * np.pi:.6f})")

    x = np.linspace(a, b, 1000)
    plt.plot(x, f(x), "r")
    plt.fill_between(x, f(x), color="grey", alpha=0.5)
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("Regla del trapecio")
    plt.grid()
    plt.show()
