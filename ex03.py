"""
Descrição: Calcular os fatoriais de 15 números e organizá-los em ordem crescente.
Parâmetros de entrada: 15 números inteiros não negativos.
Valores de saída: Vetor com os fatoriais em ordem crescente.
Autor: Miguel Santaella da Silva
"""

A = []
B = []

for i in range(15):
    numero = int(input("Digite um número inteiro não negativo: "))
    A.append(numero)

    fatorial = 1

    for j in range(1, numero + 1):
        fatorial *= j

    B.append(fatorial)

B.sort()

print("Números digitados:", A)
print("Fatoriais em ordem crescente:", B)