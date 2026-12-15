produtos = list()
produto1 = dict(nome="Teclado", preco=120.50, categoria="Periféricos", estoque=10)
produto2 = dict(nome="Mouse", preco=200, categoria="Periféricos", estoque=20)
produto3 = dict(nome="Monitor", preco=700, categoria="Periféricos", estoque=5)

produtos.append(produto1)
produtos.append(produto2)
produtos.append(produto3)

# 1. Mostre o nome do primeiro produto:
print(produtos[0]["nome"])
# 2. Mostre o preço do segundo produto:
print(produtos[1]["preco"])
# 3. Altere o estoque do ultimo produto para 9:
produtos[2]["estoque"] = 9 
# 4. Imprima a lista de dicionários atualizada no terminal.
print(produtos)
