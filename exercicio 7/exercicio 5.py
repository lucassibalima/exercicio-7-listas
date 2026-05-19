# Criando a lista de palavras
palavras = ["casa", "computador", "sol", "programacao", "python"]

# Considerando a primeira palavra como maior e menor
maior = palavras[0]
menor = palavras[0]

# Verificando a maior e a menor palavra
for i in range(len(palavras)):

    if len(palavras[i]) > len(maior):
        maior = palavras[i]

    if len(palavras[i]) < len(menor):
        menor = palavras[i]

# Mostrando os resultados
print("Lista de palavras:", palavras)
print("Palavra mais longa:", maior)
print("Palavra mais curta:", menor)