"""
Descrição: Juntar dois vetores de palavras e organizá-los em ordem decrescente.
Parâmetros de entrada: 10 palavras no primeiro vetor e 15 no segundo.
Valores de saída: Vetor com todas as palavras em ordem decrescente.
Autor: Miguel Santaella da Silva
"""

A = []
B = []

for i in range(10):
    palavra = input("Digite uma palavra para o vetor A: ")
    A.append(palavra)

for i in range(15):
    palavra = input("Digite uma palavra para o vetor B: ")
    B.append(palavra)

C = A + B
C.sort(reverse=True)

print("Vetor A:", A)
print("Vetor B:", B)
print("Vetor C em ordem decrescente:", C)