# Lê a frase
frase = input()

# Remove o ponto final, se existir
frase = frase.replace(".", "")

# Separa as palavras
palavras = frase.split()

# Mostra a quantidade de palavras
print(f"Existem {len(palavras)} palavras, são elas:\n")

# Mostra cada palavra
for i in range(len(palavras)):
    print(f"{i+1}a. palavra = {palavras[i]}")