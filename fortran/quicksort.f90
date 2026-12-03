! Quicksort iterativo (con pila explícita) sobre 1000 números aleatorios.
! Genera los datos en mildatos.txt y guarda el arreglo ordenado en
! quicksortdatos.txt.
!
! Compilar:  gfortran quicksort.f90 -o quicksort
program ordenar_quicksort
    implicit none
    integer, parameter :: n = 1000
    real :: A(n)
    integer :: i

    ! Generar datos aleatorios
    call random_seed()
    call random_number(A)
    open(18, file="mildatos.txt", status="replace")
    do i = 1, n
        write(18, '(F13.11)') A(i)
    end do
    close(18)

    call quicksort(A, n)

    open(28, file="quicksortdatos.txt", status="replace")
    do i = 1, n
        write(28, '(F13.11)') A(i)
    end do
    close(28)

    if (all(A(1:n-1) <= A(2:n))) then
        print *, "Arreglo ordenado correctamente. Datos en quicksortdatos.txt"
    else
        print *, "Error: el arreglo no quedo ordenado"
    end if

contains
    subroutine quicksort(A, n)
        integer, intent(in) :: n
        real, intent(inout) :: A(n)
        integer :: pila(2, n), tope, lo, hi, i, j
        real :: pivote, aux

        tope = 1
        pila(:, tope) = [1, n]
        do while (tope > 0)
            lo = pila(1, tope)
            hi = pila(2, tope)
            tope = tope - 1
            if (lo >= hi) cycle

            ! Partición de Lomuto
            pivote = A(hi)
            i = lo - 1
            do j = lo, hi - 1
                if (A(j) <= pivote) then
                    i = i + 1
                    aux = A(i); A(i) = A(j); A(j) = aux
                end if
            end do
            aux = A(i + 1); A(i + 1) = A(hi); A(hi) = aux

            ! Apilar primero el subarreglo más grande
            if (i - lo > hi - i - 1) then
                tope = tope + 1; pila(:, tope) = [lo, i]
                tope = tope + 1; pila(:, tope) = [i + 2, hi]
            else
                tope = tope + 1; pila(:, tope) = [i + 2, hi]
                tope = tope + 1; pila(:, tope) = [lo, i]
            end if
        end do
    end subroutine quicksort
end program ordenar_quicksort
