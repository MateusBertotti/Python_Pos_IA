# Lê o valor de a
a = int(input())

# Cria a lista
x = []

# Preenche e imprime a lista
for i in range(10):
    x.append(a + i)
    print(f"x[{i}] = {a} + {i} = {x[i]}")