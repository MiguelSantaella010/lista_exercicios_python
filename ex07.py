"""
Descrição: Criar vetores C, D e E a partir dos vetores A e B, calculando somas, fatoriais e diferenças.
Parâmetros de entrada: Dois vetores A e B com 15 números inteiros cada.
Valores de saída: Vetor E com os resultados em ordem crescente.
Autor: Miguel Santaella da Silva
"""  

A = []
B = []
C = []
D = []
E = []

for i in range(15):
    numero = int(input("Digite um número para A: "))
    A.append(numero)

for i in range(15):
    numero = int(input("Digite um número não negativo para B: "))
    B.append(numero)

soma_A = sum(A)
soma_B = sum(B)

for i in range(15):
    C.append(soma_A)

    fatorial = 1

    for j in range(1, B[i] + 1):
        fatorial *= j

    D.append(fatorial)

for i in range(15):
    resultado = (C[i] - D[i]) + (soma_A + soma_B)
    E.append(resultado)

E.sort()

print("Vetor A:", A)
print("Vetor B:", B)
print("Vetor C:", C)
print("Vetor D:", D)
print("Vetor E em ordem crescente:", E)