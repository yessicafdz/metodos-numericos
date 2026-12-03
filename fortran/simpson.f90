! Regla de Simpson 1/3 para integrar f(x) = exp(-x^2) en [0, 1].
! El número de subintervalos n debe ser par.
!
! Compilar:  gfortran simpson.f90 -o simpson
program metodo_simpson
    implicit none
    real(8) :: a, b, h, x, suma
    integer :: n, k

    a = 0.0d0
    b = 1.0d0
    print *, "Ingrese el numero de subintervalos n (par):"
    read *, n
    if (mod(n, 2) /= 0) then
        n = n + 1
        print *, "n debe ser par; se usara n =", n
    end if

    h = (b - a) / n
    suma = f(a) + f(b)
    do k = 1, n - 1
        x = a + k * h
        if (mod(k, 2) == 0) then
            suma = suma + 2.0d0 * f(x)
        else
            suma = suma + 4.0d0 * f(x)
        end if
    end do
    suma = suma * h / 3.0d0

    print *, "Integral aproximada:", suma

contains
    real(8) function f(x)
        real(8), intent(in) :: x
        f = exp(-x**2)
    end function f
end program metodo_simpson
