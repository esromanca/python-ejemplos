import pandas as pd

# Leemos el fichero CSV
df = pd.read_csv("nota-alumnos.csv", sep=";", encoding="latin1")

# Seleccionamos los alumnos de Bachillerato
bachillerato = df[df["estudios"] == "Bachillerato"]

# Seleccionamos los alumnos de ESO
eso = df[df["estudios"] == "ESO"]

# Seleccionamos los alumnos de Primaria
primaria = df[df["estudios"] == "Primaria"]


# ESTADISTICAS POR NIVEL EDUCATIVO

print("ESTADISTICAS POR NIVEL EDUCATIVO")
print("--------------------------------")

# BACHILLERATO
print("\nBACHILLERATO")

print("Nota media:", bachillerato["nota"].mean())
print("Nota máxima:", bachillerato["nota"].max())
print("Nota mínima:", bachillerato["nota"].min())
print("Edad media:", bachillerato["edad"].mean())


# ESO
print("\nESO")

print("Nota media:", eso["nota"].mean())
print("Nota máxima:", eso["nota"].max())
print("Nota mínima:", eso["nota"].min())
print("Edad media:", eso["edad"].mean())


# PRIMARIA
print("\nPRIMARIA")

print("Nota media:", primaria["nota"].mean())
print("Nota máxima:", primaria["nota"].max())
print("Nota mínima:", primaria["nota"].min())
print("Edad media:", primaria["edad"].mean())


# ESTADISTICAS GENERALES

print("\n--------------------------------")
print("ESTADISTICAS GENERALES")
print("--------------------------------")

print("Número total de alumnos:", len(df))

print("Nota media total:", df["nota"].mean())
