"""
Descrição: Converter 25 temperaturas de Celsius para Fahrenheit.
Parâmetros de entrada: 25 temperaturas em Celsius.
Valores de saída: Vetor com as temperaturas em Celsius e vetor com as temperaturas em Fahrenheit.
Autor: Miguel Santaella da Silva
"""


A = []
B = []

for i in range(25):
    C = float(input("Digite uma temperatura em Celsius: "))
    F = (C * 9/5) + 32

    A.append(C)
    B.append(F)

print("Temperaturas em Celsius:", A)
print("Temperaturas em Fahrenheit:", B)