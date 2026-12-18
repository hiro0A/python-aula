sensores = [{"nome":"Sensor 01", "temperatura":25},
            {"nome":"Sensor 02", "temperatura":40},
            {"nome":"Sensor 03", "temperatura":21},
            {"nome":"Sensor 04", "temperatura":35}]


for sensor in sensores:
    if sensor["temperatura"] > 30:
        print(sensor["nome"] + " - " +  "ALERTA")
    else:
        print(sensor["nome"] + " - " +  "OK")
