import pandas as pd

# Leemos el fichero CSV
midf = pd.read_csv("nota-alumnos.csv", sep=";", encoding="latin1")

# Calculamos las estadísticas de las notas por estudios
estadisticas = midf.groupby("estudios")["nota"].agg(["mean", "min", "max"])

# Mostramos los resultados
print("ESTADISTICAS POR NIVEL EDUCATIVO")
print("--------------------------------")
print(estadisticas)

# Calculamos la edad media por estudios
edad_media = midf.groupby("estudios")["edad"].mean()

print("\nEDAD MEDIA POR NIVEL EDUCATIVO")
print("--------------------------------")
print(edad_media)

# Estadísticas generales
print("\nESTADISTICAS GENERALES")
print("--------------------------------")

print("Número total de alumnos:", len(midf))

print("Nota media total:", midf["nota"].mean())
