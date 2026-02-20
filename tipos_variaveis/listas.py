# Declaracao
minha_lista = [1, 2, 3, 4, 5, "Thiago", True, False]

# Exibindo a lista
print("Minha lista:", minha_lista)

# Exibindo os elementos da lista
minha_lista[0] = "python"
print("Minha lista 0:", minha_lista[0])
print("Minha lista 5:", minha_lista[5])
print(minha_lista[1:7])
print(minha_lista[:6])  # Mostrar desde o comeco ate o item alvo da lista = adicionar +1
print(minha_lista[3:])  # Mostrar a partir de um item especifico em diante

# Metodo .append(): adiciona um elemento ao final da lista
minha_lista.append(6)
print("lista alterada:", minha_lista)

# Metodo index retorna a posicao na primeira ocorrencia do valor especificado
index = minha_lista[6]  # 8

# Metodo .insert() insere um elemento em um indice especifico
minha_lista.insert(2, 10)
print("apos o insert:", minha_lista)

# Metodo .pop() remove e retora o elemento de um indice especifico
elemento_removido = minha_lista.pop(3)
print("elemento removido:", minha_lista)

# Metodo .remove() remove o elemento com o valor especificado
minha_lista.remove(True)
print("apos o remove:", minha_lista)

# Metodo .sort() organiza a lista em ordem crescente
# Minha_lista.sort()
