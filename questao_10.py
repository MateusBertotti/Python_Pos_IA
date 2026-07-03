# Lê o tamanho da lista
n = int(input())

# Cria as listas
lista1 = []
lista2 = []

# Lê os valores e monta a segunda lista
for i in range(n):
    valor = int(input())
    lista1.append(valor)

    if valor < 0:
        lista2.append(-1)
    elif valor == 0:
        lista2.append(0)
    else:
        lista2.append(1)

# Exibe as listas
print(lista1)
print(lista2)