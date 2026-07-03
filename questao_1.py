# Entrada
valor = float(input())

# Cálculos
desconto = valor * 0.10
valor_final = valor - desconto

# Saída
print(f"Valor do Produto  = R$ {valor:.2f}")
print(f"Valor do Desconto = R$ {desconto:.2f}")
print(f"Valor Final       = R$ {valor_final:.2f}")