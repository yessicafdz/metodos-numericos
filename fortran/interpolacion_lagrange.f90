! Interpolación polinomial de Lagrange sobre 11 puntos tabulados.
!
! Compilar:  gfortran interpolacion_lagrange.f90 -o interpolacion
program metodo_interpolacion
    implicit none
    integer, parameter :: n = 11
    real(8) :: x(n), y(n), x0

    x = [0d0, 1d0, 2d0, 3d0, 4d0, 5d0, 6d0, 7d0, 8d0, 9d0, 10d0]
    y = [0.0d0, 0.8414d0, 0.9093d0, 0.1411d0, -0.7568d0, 0.0872d0, &
         0.1045d0, 0.1219d0, 0.1392d0, 0.1564d0, 0.1736d0]

    print *, "Ingrese el valor de x que desea interpolar:"
    read *, x0
    print *, "P(x0) =", lagrange(n, x0, x, y)

contains
    real(8) function lagrange(n, x0, x, y)
        integer, intent(in) :: n
        real(8), intent(in) :: x0, x(n), y(n)
        real(8) :: producto
        integer :: k, j
        lagrange = 0.0d0
        do k = 1, n
            producto = 1.0d0
            do j = 1, n
                if (k /= j) producto = producto * (x0 - x(j)) / (x(k) - x(j))
            end do
            lagrange = lagrange + producto * y(k)
        end do
    end function lagrange
end program metodo_interpolacion
