print("Bem vindo a entrevista de emprego!")
nome = input("Digite seu nome: ")
area = input("Qual sua area de interesse? ")
objetivo = input("Qual seu objetivo de vida? ")
disponibilidade = input("Qual sua disponibilidade (manha/tarde/noite): ")
nivel = input("Qual seu nível (iniciante/intermediario/avancado): ")
hobbies = input("Qual seu hobbies? ")

print(f"""
=======================
RESUMO DA ENTREVISTA
----------------------
Nome: {nome}
Area: {area}
Objetivo: {objetivo}
Disponibilidade: {disponibilidade}
Nivel: {nivel}
Hobbies: {hobbies}
=============================
Obrigado(a), {nome}! Em breve entraremos em contato.
""")