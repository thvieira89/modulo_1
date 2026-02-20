# Exemplo
def saudacao(nome):
    print(f"Ola, {nome}!")


saudacao("Alice")
saudacao("Thiago")


def quadrado(numero):
    resultado = numero**2
    return resultado


resultado_quadrado = quadrado(12)
print("Resultado da funcao quadrado:", resultado_quadrado)


def soma(num1, num2):
    resultado = num1 + num2
    return resultado


resultado_soma = soma(10, 10)
print("Resultado da funcao soma:", resultado_soma)
