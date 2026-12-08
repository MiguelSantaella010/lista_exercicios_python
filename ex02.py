"""
Descrição: Contar a quantidade de números pares e ímpares.
Parâmetros de entrada: 30 números inteiros.
Valores de saída: Quantidade de números pares e quantidade de números ímpares.
Autor: Miguel Santaella da Silva
"""

A = []
pares = 0
impares = 0

for i in range(30):
    numero = int(input("Digite um número inteiro: "))
    A.append(numero)

    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Vetor:", A)
print("Quantidade de pares:", pares)
print("Quantidade de ímpares:", impares)