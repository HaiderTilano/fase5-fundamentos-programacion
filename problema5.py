print("======================================")
print("       CONTROL DE HORAS TRABAJADAS")
print("======================================")

print("\nREGISTRO DE HORAS SEMANALES\n")

# Matriz con los datos de los trabajadores
recursos = [
    ["Carlos", 8, 8, 8, 8, 9],
    ["Andres", 8, 8, 8, 8, 8],
    ["Pedro", 9, 9, 9, 9, 9],
    ["Luis", 7, 8, 8, 8, 8]
]

# Funcion para calcular las horas semanales
def calcular_horas(fila):
    return sum(fila[1:])

# Funcion para clasificar la jornada laboral
def clasificar_jornada(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"

# Recorrer los recursos y mostrar los resultados
print("RESULTADOS:\n")

for recurso in recursos:
    nombre = recurso[0]
    total = calcular_horas(recurso)
    jornada = clasificar_jornada(total)

    print(f"Trabajador: {nombre} | Horas: {total} | Jornada: {jornada}")

print("\n======================================")
print("          FIN DEL PROGRAMA")
print("======================================")
