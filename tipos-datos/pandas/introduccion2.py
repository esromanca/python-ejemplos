import csv

# Variables de Bachillerato
suma_bach = 0
contador_bach = 0
max_bach = 0
min_bach = 10
edad_bach = 0

# Variables de ESO
suma_eso = 0
contador_eso = 0
max_eso = 0
min_eso = 10
edad_eso = 0

# Variables de Primaria
suma_prim = 0
contador_prim = 0
max_prim = 0
min_prim = 10
edad_prim = 0

# Variables generales
suma_total = 0
contador_total = 0
edad_total = 0
# Abrimos el fichero CSV
with open("nota-alumnos.csv", "r", encoding="latin1") as archivo:

    lector = csv.reader(archivo, delimiter=";")

    # Saltamos la cabecera
    next(lector)

    for registro in lector:

        nombre = registro[0]
        apellidos = registro[1]
        nota = float(registro[2])
        edad = int(registro[3])
        estudios = registro[4]

        # Datos generales
        suma_total = suma_total + nota
        contador_total = contador_total + 1
        edad_total = edad_total + edad
        # Bachillerato
        if estudios == "Bachillerato":

            suma_bach = suma_bach + nota
            contador_bach = contador_bach + 1
            edad_bach = edad_bach + edad

            if contador_bach == 1 or nota > max_bach:
                max_bach = nota

            if contador_bach == 1 or nota < min_bach:
                min_bach = nota

        # ESO
        elif estudios == "ESO":

            suma_eso = suma_eso + nota
            contador_eso = contador_eso + 1
            edad_eso = edad_eso + edad

            if contador_eso == 1 or nota > max_eso:
                max_eso = nota

            if contador_eso == 1 or nota < min_eso:
                min_eso = nota

        # Primaria
        elif estudios == "Primaria":

            suma_prim = suma_prim + nota
            contador_prim = contador_prim + 1
            edad_prim = edad_prim + edad

            if contador_prim == 1 or nota > max_prim:
                max_prim = nota

            if contador_prim == 1 or nota < min_prim:
                min_prim = nota


# MOSTRAR RESULTADOS

print("ESTADISTICAS POR NIVEL EDUCATIVO")
print("--------------------------------")

# Bachillerato
if contador_bach > 0:
    print("\nBACHILLERATO")
    print("Nota media:", suma_bach / contador_bach)
    print("Nota máxima:", max_bach)
    print("Nota mínima:", min_bach)
    print("Edad media:", edad_bach / contador_bach)
    print("Número Alumnos de Bachillerato:", contador_bach)

# ESO
if contador_eso > 0:
    print("\nESO")
    print("Nota media:", suma_eso / contador_eso)
    print("Nota máxima:", max_eso)
    print("Nota mínima:", min_eso)
    print("Edad media:", edad_eso / contador_eso)
    print("Número de alumnos de ESO:", contador_eso)

# Primaria
if contador_prim > 0:
    print("\nPRIMARIA")
    print("Nota media:", suma_prim / contador_prim)
    print("Nota máxima:", max_prim)
    print("Nota mínima:", min_prim)
    print("Edad media:", edad_prim / contador_prim)
    print("Número de alumnos de Primaria:", contador_prim)

# Estadísticas generales
print("\n--------------------------------")
print("ESTADISTICAS GENERALES")
print("--------------------------------")

print("Número total de alumnos:", contador_total)
print("Nota media total:", suma_total / contador_total)
print("Edad media total:", edad_total / contador_total)
