# Entrada
valor = float(input())

if (valor < 5000):
    # Cálculos
    desconto = valor * 0.10
    valor_final = valor - desconto
    # Saída
    print(f"Valor do Produto        = R$ {valor:.2f}")
    print(f"Valor do Desconto (10%) = R$ {desconto:.2f}")
    print(f"Valor Final             = R$ {valor_final:.2f}")

else:
    # Cálculos
    desconto = valor * 0.15
    valor_final = valor - desconto
    # Saída
    print(f"Valor do Produto        = R$ {valor:.2f}")
    print(f"Valor do Desconto (15%) = R$ {desconto:.2f}")
    print(f"Valor Final             = R$ {valor_final:.2f}")
