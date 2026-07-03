# Lê o tamanho da lista
n = int(input())

# Cria a lista
lista = []

for i in range(n):
    if i % 2 == 0:
        lista.append(0)
    else:
        lista.append(1)

# Exibe a lista no formato solicitado
print("{", end="")

for i in range(len(lista)):
    print(lista[i], end="")
    if i < len(lista) - 1:
        print(", ", end="")

print("}")