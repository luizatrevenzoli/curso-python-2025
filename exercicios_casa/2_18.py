
dados = {}

while True:
    frase = input("Entre com uma frase: ")
    if frase == "":
         break

    if frase not in dados:
        dados[frase] = 1
    else:
        dados[frase] += 1

for i in dados:
    print(i, "->", dados[i])


# %% 

dados = {
    "oi": 1,
    "Ola": 10,
    "Oi, tudo bem": 3,
    "test": 2,
    "teste": 5,
}

items = list(dados.items())
items.sort(key=lambda x: x[-1], reverse=True)

for i, j in items:
    print(i, "->", j)