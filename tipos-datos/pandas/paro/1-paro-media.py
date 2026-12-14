import pandas as pd

# Leer el CSV
df = pd.read_csv("paro-completo.csv", encoding="latin-1", sep=";")

# Convertir Total a numérico
df["Total"] = df["Total"].str.replace(",", ".")
df["Total"] = pd.to_numeric(df["Total"], errors="coerce")

# Hace mos la media usando la columna Total
media_total = df["Total"].mean()
print(f"La media total de paro es: {media_total:.2f}")
