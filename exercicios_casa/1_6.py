segundos_totais = int(input("Digite o número de segundos: "))

horas = segundos_totais // 3600
resto = segundos_totais % 3600

minutos = resto // 60
segundos = resto % 60

print(f"{horas}:{minutos}:{segundos}")

