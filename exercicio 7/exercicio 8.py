# Criando a lista
quadrados = []

# Adicionando os números de 1 a 10 ao quadrado
for i in range(1, 11):
    quadrados.append(i ** 2)

# Calculando a soma dos elementos
soma = sum(quadrados)

# Mostrando os resultados
print("Lista dos quadrados:")
print(quadrados)

print("\nSoma dos elementos:")
print(soma)