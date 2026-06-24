vetor = []

for i in range(5):
    numero = int(input(f"insira o valor {i+1}:"))
    vetor.append(numero)

add = sum(vetor)
media = add / 5 
print ()
print(f"A soma dos valores é:", add)
print(f"A médias dos valores é:", media)
print ()
