saldo_total = 0


while True:
    saldo = input("Digite um saldo: ")
    if saldo == "":
        break

    saldo_total += float(saldo)

print(saldo_total)
