
# %%

def juros_compostos(aporte, taxa, anos):
    return aporte * (1 + taxa) ** anos

# %% 

juros_compostos(aporte=1000, taxa=0.13, anos=4)

# %%
