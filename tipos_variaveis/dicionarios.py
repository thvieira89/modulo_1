# Dicionário é uma coleção não ordenada de chaves-valor

pessoa = {"nome": "João", "idade": 30, "cidade": "São Paulo"}

print(pessoa)

print(pessoa["nome"])
print(pessoa["idade"])
print(pessoa["cidade"])

pessoa["sobrenome"] = "Silva"

print(pessoa)
pessoa["idade"] = 31
print(pessoa["idade"])

# Removendo um par chave-valor
del pessoa["sobrenome"]
print(pessoa)

# Método keys(), values(), items()
chaves = list(pessoa.keys())
print("chaves do dicionario: ", chaves)
print("primeira chave:", chaves[0])

valores = list(pessoa.values())
print("primeiro valor:", valores[0])

itens = list(pessoa.items())
print("pares chave-valor do dicionario:", itens)
print("primeiro valor: %s = %s" % (itens[0][0], itens[0][1]))
