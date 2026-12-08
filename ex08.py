"""
Descrição: Criar uma matriz com os resultados de três operações sobre cada elemento do vetor.
Parâmetros de entrada: 10 números inteiros não negativos.
Valores de saída: Matriz com o número somado a 5, seu fatorial e seu quadrado.
Autor: Miguel Santaella da Silva
"""



A = []
M = []

for i in range(10):
    numero = int(input("Digite um número inteiro não negativo: "))
    A.append(numero)

for i in range(10):
    fatorial = 1

    for j in range(1, A[i] + 1):
        fatorial *= j

    linha = [A[i] + 5, fatorial, A[i] ** 2]
    M.append(linha)

print("Vetor A:", A)
print("Matriz M:")

for linha in M:
    print(linha)