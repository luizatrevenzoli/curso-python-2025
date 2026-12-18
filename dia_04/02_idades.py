
# %%
idades = [17,32,56,87]
print(idades)

# %%

idades.append(42)
print(idades)


# %%

# fazer uma lista vazia

idades = []

while True:
    idade = input("Entre com a idade: ")

    if idade == "":
        break

    idades.append(int(idade))

media = sum(idades)/len(idades)
minimo = min(idades)
maximo = max(idades)
qtde = len(idades)


print("media: ", media)
print("minimo: ", minimo)
print("maximo: ", maximo)
print("qtde: ", qtde)



# %%
