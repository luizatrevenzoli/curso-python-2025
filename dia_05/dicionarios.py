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


print(dados_teo)

# %%

dados_teo["formacao"][-1]




