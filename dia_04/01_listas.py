# %%

#uma maneira de definir listas
idades = [28, 42, 43, 35, 39, 28, 38]

print(idades)

# %%

teo = ["Téo", "Calvo", 32, 1, "Casado", 2342.98]

print(teo)

# %%
type(teo)

# %%
# idade
print(teo[0])

# renda
print(teo[2])

# %%

idades = [28, 42, 43, 35, 39, 28, 38]

print("soma idades:", sum(idades))

print("qtde idades:", len(idades))

print("media idades:", sum(idades)/ len(idades))

print("menor idades:", min(idades))

print("maior idades:", max(idades))

# %% 

teo = ["Téo Calvo", 32, "True", "Casado",
       ["Estagiário", "ds jr.", "ds pleno", "ds sr.", "head"],
       [1500, 4000, 4500, 6000, 10000],
       ["Ana", "Maria", "Claudia"]]

print("Tamanho do téo:", len(teo))

teo[6][0]

exs = teo[6]
primeira_ex = exs[0]
print(primeira_ex)

# %%
tamanho = len(teo)

pos = tamanho -1

exs = teo[pos]

teo[pos][len(exs)-1]

# %%

teo

teo[-1][-1]

teo[-1][-2]

teo[-1][-3]

# %%

teo[0:4]

# %% 

teo[4][3:5]

teo[4][-2:] #pega os dois elementos no fim da lista

# %%

teo[:4]

# %% 

# teo[ start : stop ] # Se eu oculto o start eu começo no começo da lista
# se ocultar o stop significa que vou até o final da lista

teo[0:]
teo[:9]

# %% 

salarios = teo[5]
salarios


salarios[ : : -1]

#teo[ start : stop : step]

# %%






# %%

#como navegar na lista de trás pra frente 

teo








