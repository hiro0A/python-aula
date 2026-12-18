temperatura = int(input("Digite a temperatura: "))

if temperatura >= 80:
    print("Alerta de alta temperatura")
else: 
    print("Temperatura normal")


temperatura = int(input("Digite a temperatura: "))

while temperatura <= 80:
    print(f"Monitorando a temperatura... {temperatura}")
    if temperatura >= 80:
        print("Temperatura elevada.")
    temperatura += 5

