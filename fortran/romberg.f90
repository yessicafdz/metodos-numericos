! Integración de Romberg: regla del trapecio con extrapolación de Richardson.
! Construye la tabla R(n, m) hasta alcanzar la tolerancia.
!
! Compilar:  gfortran romberg.f90 -o romberg
program metodo_romberg
    implicit none
    integer, parameter :: nmax = 20
    real(8), parameter :: tol = 1.0d-9
    real(8) :: R(nmax, nmax), a, b, h, suma
    integer :: n, k, m

    print *, "Ingrese el limite inferior:"
    read *, a
    print *, "Ingrese el limite superior:"
    read *, b

    R = 0.0d0
    R(1, 1) = 0.5d0 * (b - a) * (f(a) + f(b))   ! primer trapecio

    do n = 1, nmax - 1
        h = (b - a) / 2.0d0**n
        suma = 0.0d0
        do k = 1, 2**(n - 1)
            suma = suma + f(a + (2 * k - 1) * h)  ! solo los puntos nuevos
        end do
        R(n + 1, 1) = 0.5d0 * R(n, 1) + h * suma

        do m = 2, n + 1                           ! extrapolación de Richardson
            R(n + 1, m) = R(n + 1, m - 1) + (R(n + 1, m - 1) - R(n, m - 1)) / (4.0d0**(m - 1) - 1.0d0)
        end do

        print '(*(F14.8))', R(n + 1, 1:n + 1)

        if (abs(R(n + 1, n + 1) - R(n, n)) < tol) then
            print *, "Integral aproximada:", R(n + 1, n + 1)
            print *, "Niveles usados:", n + 1
            stop
        end if
    end do
    print *, "No se alcanzo la tolerancia. Ultima aproximacion:", R(nmax, nmax)

contains
    real(8) function f(x)
        real(8), intent(in) :: x
        f = x**2
    end function f
end program metodo_romberg
