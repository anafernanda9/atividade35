# O usuário informa sua categoria de cliente
#  (bronze, prata, ouro, diamante) e o valor da compra.
# Bronze: sem desconto
# Prata: 5%
# Ouro: 10%
# Diamante: 15%
# Calcule e mostre o valor final com desconto.
categoria = input("Digite sua categoria (bronze, prata, ouro, diamante): ")
valor = float(input("Digite o valor da compra: "))

if categoria=="bronze":
    desconto=0
elif categoria == "prata":
    desconto = 0.05
elif categoria == "ouro":
    desconto = 0.10
elif categoria == "diamante":
    desconto = 0.15
else:
    desconto = 0
    print("Categoria inválida! Nenhum desconto aplicado.")
    valor_final = valor - (valor * desconto)
    print(f"Valor final com desconto: R$ {valor_final:.2f}")
