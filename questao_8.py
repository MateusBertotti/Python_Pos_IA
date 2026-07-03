# Cria a lista
lista = []

# Lê os 7 valores
for i in range(7):
    valor = int(input())
    lista.append(valor)

# Ordena a lista
lista.sort()

# Exibe a lista
for i in range(len(lista)):
    print(f"x[{i}] = {lista[i]}")

# Mostra o menor e o maior elemento
print()
print(f"Menor elemento, x[0] = {lista[0]}")
print(f"Maior elemento, x[6] = {lista[6]}")