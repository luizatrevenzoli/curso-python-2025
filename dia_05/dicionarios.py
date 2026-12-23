# %%

lista = [2, 212, "teo", ["ds", "de", "da"], True]

lista[2]

# %% 

# pares de chave/valor

dados_teo = {
    "sobrenome":"Calvo",
    "nome":"Téo",
    "filhos":True,
    "formacao":["estatística", "bigdata", "datascience"],
    "cargos":[
        {"nome": "ds jr", "empresa": "tapps"},
        {"nome": "ds pl", "empresa": "saas"},
        {"nome": "ds sr", "empresa": "boticario"},
        {"nome": "ds espec.", "empresa": "via varejo"},
    ]
}   

# %%

print(dados_teo)
print(dados_teo["formacao"][-1])
print(dados_teo["cargos"][-1]["empresa"])

# %%

dados_teo["estado civil"] = "casado"

print(dados_teo)

# %% 

print("chaves: ", dados_teo.keys)

# acessa as chaves do dicionário

print(dados_teo.values())
print("Items: ", dados_teo.items())

# %% 

for i in [10,20,45,28,"Téo"]:
    print(i)


# %%

for i in dados_teo:
    print(i, "->", dados_teo[i])

# %% 

# %%
for item in dados_teo.items():
    print(item)

# %% 

for [chave, valor] in dados_teo.items():
    print(chave, "->", valor)


