# Lista
lista = [10, 2, 7, 8, 5, 3, 22, 17, 18]
 
# Entrada
item = int(input())
 
# Exibe a lista com índices
print("{", end="")
for i in range(len(lista)):
    print(f"{i}:{lista[i]}", end="")
    if i < len(lista) - 1:
        print(", ", end="")
print("}")
 
# Busca sequencial
encontrou = False
 
for i in range(len(lista)):
    if lista[i] == item:
        print(f"\nItem: {item}, foi encontrado na posicao {i}.")
        encontrou = True
        break
 
if not encontrou:
    print(f'\nItem: {item}, "nao" foi encontrado.')