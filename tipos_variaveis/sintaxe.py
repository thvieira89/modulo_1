# Método Count

nome = "Thiago"
sobrenome = "Vieira"
nome_completo = "Thiago Vieira"

# Método .count conta quantas ocorrências da mesma letra
print(nome.count("a"))

# Método .find retorna o índice da primeira ocorrência letra
print(nome.find("a"))

# Método .encode codifica a string em bytes, .decode transforma em string
print(nome.encode())
print(nome.encode().decode())

# Método .replace (o que, por)
print(nome.replace("a", "123"))

# Método .join adiciona o argumento selecionado entre cada índice
"-".join("Thiago")

# Método .split separa a string em listas
print(nome_completo.split())

# Método .strip remove tudo o que está no começo e no final da string
# .rstrip remove somente da direita

# Método .startswith compara o início da string com o parâmetro passado
print(nome.startswith("Th"))  # True
print(nome.startswith("Ga"))  # False

# Métodos in e not it -> Verifica se existe a ocorrência dentro de uma variável
"hi" in nome  # True
"abc" in nome  # False
"abc" not in nome  # True
