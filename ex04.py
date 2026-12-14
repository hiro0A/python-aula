nome = str(input("Digite seu nome completo: "))
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))
cidade = str(input("Digite sua cidade: "))
trabalhando = bool(int(input("Está trabalhando? Digite [0] para NÃO ou [1] para SIM! \n")))

print(f"""
Nome: {nome} {type(nome)}
Idade: {idade} {type(idade)}
Altura: {altura} {type(altura)}
Cidade: {cidade} {type(cidade)}
Trabalhando: {trabalhando} {type(trabalhando)}
""")