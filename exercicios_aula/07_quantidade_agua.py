texto = """
Escolha a sua água para comprar
(1) Água Mineral
(2) Água com Gás
"""

opcao = input(texto)

valor_item = 0
if opcao == "1":
    valor_item = 1.50
elif opcao == "2":
    valor_item = 2.50


if valor_item == 0:
    print("Entre com uma opção válida.")

else:
    qtde = input("Quantas garrafas? ")
    qtde = int(qtde)
    valor_total = valor_item * qtde
    print("O valor da sua conta é R$", valor_total)

