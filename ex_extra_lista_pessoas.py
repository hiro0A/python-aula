pessoas = []

pessoa1 = dict(nome="Ana", idade=28, profissao="Desenvolvedora ")
pessoa2 = dict(nome="Carlos", idade=31, profissao="Analista")
pessoa3 = dict(nome="Bia", idade=25, profissao="Estagiaria")

pessoas.append(pessoa1)
pessoas.append(pessoa2)
pessoas.append(pessoa3)

#1. Qual é o nome da primeira pessoa?
print(pessoas[0]["nome"])
#2. Qual é o cargo de Carlos?
print(pessoas[1]["profissao"])
#3. Qual é a idade de Bia?
print(pessoas[2]["idade"])

