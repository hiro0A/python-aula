# Conte de 1 até 60 utilizando prints
# print(1)
# print(2)
# print(3)
# print(4)
# print(5)

# lacos de repetição / loops

numero = 1

while numero <= 60:
    print(numero)
    numero += 1

dic = {"nome":"lasanha", "preco":5.99}
compras = ["feijao", "farinha", "arroz", dic]

for numero in range(2):
    print(compras[numero]["nome"], compras[numero]["preco"])

# for i in 