"""
Inversión de matrices por Gauss-Jordan (sin NumPy) y solución de un sistema
lineal Ax = b como x = A⁻¹b. Los datos se capturan por teclado.
"""
def Crear_Matriz(n,m):                       #(num de filas , num de columnas)
    C=[]
    for i in range(n):
        x=[0]*m
        C.append(x)
    return C
    
def Llenar_Matriz(n,m,C):                    #(num de filas , num de columnas, Matriz a llenar)
    for i in range(n):
        for j in range (m):
            print("Ingrese el elemento del valor", i+1,j+1)
            C[i][j]=float(input())
    return C

def Matriz_Identidad(n,C):                #(num de filas y columnas, matriz a llenar)
    for i in range(n):
        for j in range(n):
            C[i][j]=0
            if i==j:
                C[i][j]=1
    return C

def Multiplicar_Matrices(n,m,nb,A,B,C):      #(num de filas A , num de columnas A y filas de B, num de columnas de B, matriz 1, matriz 2, matriz resultante)        
    for i in range(n):
        for j in range (nb):
            for k in range(m):
                C[i][j] += A[i][k]*B[k][j]
    return C

def Imprimir_Matriz(A):                   #(Matriz a imprimir)
    [print(x) for x in A]

def Invertir_Matriz(n,A,B):                #(num de filas y columnas, Matriz a invertir, Matriz identidad)
    for i in range(n):
        # Hacer que el elemento diagonal sea igual a 1
        factor=A[i][i]
        for j in range(n):
            A[i][j]/=factor
            B[i][j]/=factor

        # Hacer ceros en las demás filas
        for k in range(n):
            if k!=i:
                factor=A[k][i]
                for j in range(n):
                    A[k][j]-=factor*A[i][j]
                    B[k][j]-=factor*B[i][j]

    return A,B     #Matriz identidad, Matriz invertida





######################
#Invertir matrices
n=int(input("Ingresa el número de filas y columnas de la matriz cuadrada: "))

M=Crear_Matriz(n,n)
iden=Crear_Matriz(n,n)

print("\nLlene la matriz a invertir: ")
M=Llenar_Matriz(n,n,M)

#Se llena la matriz identidad
iden=Matriz_Identidad(n,iden)

#Se invierte la matriz
iden,inver=Invertir_Matriz(n,M,iden)

#Se imprimen las matrices
print("\nLa matriz identidad es: ")
Imprimir_Matriz(iden)

print("\nLa matriz invertida es: ")
Imprimir_Matriz(inver)



##########################
#Obtener Resultados

#Crear matriz de terminos independientes
B=Crear_Matriz(n,1)
#Crear matriz solución
result=Crear_Matriz(n,1)

print("\nLlene la matriz de términos independiente: ")
B=Llenar_Matriz(n,1,B)

#Multiplicar matrices
result=Multiplicar_Matrices(n,n,1,inver,B,result)

print("\nLos resultados son: ")
Imprimir_Matriz(result)









