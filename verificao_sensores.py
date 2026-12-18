
# Uma máquina possui vários sensores que precisam ser verificados. O sistema recebe uma lista com os nomes dos sensores instalados. O programa deve percorrer a lista e informar que cada sensor está sendo verificado.

sensores = ["Sensor 01", "Sensor 02", "Sensor 03", "Sensor 04"]

sensores.append("Sensor 05")
sensores.append("Sensor 06")
sensores.append("Sensor 07")

for sensor in sensores:
    print(f"Verificando {sensor}")