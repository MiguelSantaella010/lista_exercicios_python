"""
Descrição: Calcular a soma dos quadrados dos elementos de dois vetores.
Parâmetros de entrada: Dois vetores com 10 números inteiros cada.
Valores de saída: Vetor com os resultados em ordem decrescente.
Autor: Miguel Santaella da Silva
"""

A = []
B = []
C = []

for i in range(10):
    numero = int(input("Digite um número para o vetor A: "))
    A.append(numero)

for i in range(10):
    numero = int(input("Digite um número para o vetor B: "))
    B.append(numero)

for i in range(10):
    resultado = A[i] ** 2 + B[i] ** 2
    C.append(resultado)

C.sort(reverse=True)

print("Vetor A:", A)
print("Vetor B:", B)
print("Vetor C em ordem decrescente:", C)