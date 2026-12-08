"""
Descrição: Trocar as posições dos elementos de um vetor.
Parâmetros de entrada: 6 números reais.
Valores de saída: Vetor original e vetor com as posições trocadas.
Autor: Miguel Santaella da Silva
"""

A = []
B = [0] * 6

for i in range(6):
    numero = float(input("Digite um número: "))
    A.append(numero)

for i in range(6):
    if i % 2 == 0:
        B[i] = A[i + 1]
    else:
        B[i] = A[i - 1]

print("Vetor original:", A)
print("Vetor modificado:", B)

