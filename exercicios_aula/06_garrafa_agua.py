texto = """
Escolha a sua água para comprar
(1) Água Mineral
(2) Água com Gás
"""

opcao = input(texto)

conta = 0
if opcao == "1":
    conta = 1,50
elif opcao == "2":
    conta = 2,50

if conta == 0:
    print("Opção inválida")  
else:
    print("O valor da sua conta é R$", conta)
