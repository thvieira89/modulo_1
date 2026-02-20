lista = [1, 2, 3, 4, 5]
for elemento in lista:
    print(elemento)

tupla = (1, 2, 3, 4, 5)
for elemento in tupla:
    print(elemento)

pessoa = {"nome": "João", "idade": 30, "cidade": "São Paulo"}
print("For utilizando dicionario - chaves")
for chave in pessoa.keys():
    print(chave)

print("For utilizando dicionario - valores")
for valor in pessoa.values():
    print(valor)

print("\nFor utilizando dicionario - itens")
for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")

# range() - retorna uma lista em formato numérico
print(list[range(0, 10)])  # [0,1,2,3,4,5,6,7,8,9]

for numero in range(5):
    print("\n Numero:", numero)

# utilizando a funcao range com len()
lista = [1, 2, 3, 4, 5]
for indice in range(0, len(lista)):
    print("Indice:", indice)
    print("Elemento:", lista[indice])

# Enumerate()
lista_enumerate = ["a", "b", "c"]
for indice, valor in enumerate(lista_enumerate):
    print(f"{indice}: {valor}")
