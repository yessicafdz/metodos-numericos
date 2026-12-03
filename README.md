# Métodos numéricos en Python y Fortran

Implementaciones desde cero de métodos numéricos clásicos, en **Fortran 90** y **Python**, hechas en las materias de Lenguajes de Programación y Métodos Numéricos (Licenciatura en Física, FCFM-UANL).

| Método | Fortran | Python |
|---|---|---|
| Raíces: Newton-Raphson (derivada numérica) | `fortran/newton.f90` | `python/newton.py` |
| Integración: regla del trapecio | | `python/trapecio.py` |
| Integración: regla de Simpson 1/3 | `fortran/simpson.f90` | |
| Integración: Romberg (extrapolación de Richardson) | `fortran/romberg.f90` | `python/romberg.py` |
| Interpolación de Lagrange | `fortran/interpolacion_lagrange.f90` | `python/interpolacion_lagrange.py` |
| Polinomio interpolador (matriz de Vandermonde) | | `python/polinomio_interpolador.py` |
| Inversión de matrices por Gauss-Jordan y sistemas lineales | | `python/gauss_jordan.py` |
| Ordenamiento Quicksort iterativo (pila explícita) | `fortran/quicksort.f90` | |

## Uso

**Fortran** (con `gfortran`):

```bash
cd fortran
gfortran romberg.f90 -o romberg
./romberg
```

**Python**:

```bash
pip install -r requirements.txt
cd python
python romberg.py
```

## Validación

| Prueba | Resultado | Valor exacto |
|---|---|---|
| Simpson, ∫₀¹ e^(−x²) dx, n = 10 | 0.746825 | 0.746824 |
| Romberg, ∫₂⁷ x² dx | 111.666667 | 335/3 = 111.666667 |
| Trapecio, área de semicírculo r = 4, n = 1000 | 25.1319 | 8π = 25.1327 |
| Quicksort, 1000 números aleatorios | verificación automática de orden | ✓ |

## Tecnologías

Fortran 90 · Python · NumPy · Matplotlib
