# %%

# Quais números são divisíveis por 4 entre 1 e 100?

count = 4
while count <= 100:
    resto = count % 4
    if resto == 0:
        print(count)
    count += 1


# %%

for i in range(4, 101):
    if i % 4 == 0:
        print(i)