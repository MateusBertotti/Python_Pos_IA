vetor = []

for i in range(3):
    numero = int(input(f"insira o valor {i+1}:"))
    vetor.append(numero)

maior = max(vetor)

print(f"o maior valor é =", maior)