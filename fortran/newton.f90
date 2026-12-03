! Método de Newton-Raphson para encontrar una raíz de f(x) = tan(x) - x/2.
! La derivada se aproxima con diferencias finitas.
! Además guarda la función en func.txt para graficarla.
!
! Compilar:  gfortran newton.f90 -o newton
module funciones_newton
    implicit none
contains
    real(8) function f(x)
        real(8), intent(in) :: x
        f = tan(x) - 0.5d0 * x
    end function f

    real(8) function derivada(x)
        real(8), intent(in) :: x
        real(8), parameter :: h = 1.0d-6
        derivada = (f(x + h) - f(x)) / h
    end function derivada

    real(8) function siguiente(x)
        real(8), intent(in) :: x
        siguiente = x - f(x) / derivada(x)
    end function siguiente
end module funciones_newton

program metodo_newton
    use funciones_newton
    implicit none
    real(8), parameter :: tol = 1.0d-9
    integer, parameter :: max_iter = 100
    real(8) :: x, j
    integer :: i

    print *, "Ingrese el valor inicial x0:"
    read *, x

    i = 1
    do while (abs(x - siguiente(x)) > tol .and. i < max_iter)
        print *, x
        x = siguiente(x)
        i = i + 1
    end do

    print *, "Raiz:", x
    print *, "Iteraciones:", i

    ! Tabla de la función para graficar
    open(10, file="func.txt", status="replace")
    j = -5.0d0
    do while (j <= 10.0d0)
        write(10, *) j, f(j)
        j = j + 0.15d0
    end do
    close(10)
end program metodo_newton
