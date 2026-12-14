import pandas as pd

# Leer el CSV
df = pd.read_csv("paro-completo.csv", encoding="latin-1", sep=";")

# Convertir Total a numérico
df["Total"] = df["Total"].str.replace(",", ".")
df["Total"] = pd.to_numeric(df["Total"], errors="coerce")

sexo = input("Introduce el sexo (Hombres o Mujeres) que buscas: ")
filtro_sexo = df[df["Sexo"].str.contains(sexo, case=False, na=False)]
media = filtro_sexo["Total"].mean()
print(f"La media del paro de las {sexo} es {media:.2f}")
#print(filtro_sexo)
