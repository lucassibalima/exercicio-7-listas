import random

# Criando a lista vazia
numeros = []

# Gerando 10 números aleatórios
for i in range(10):
    numero = random.randint(1, 100)
    numeros.append(numero)

# Mostrando a lista
print("Lista de números aleatórios:")
print(numeros)