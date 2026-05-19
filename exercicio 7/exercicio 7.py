# Criando a lista de 1 a 100
numeros = []

for i in range(1, 101):
    numeros.append(i)

# Imprimindo apenas os números pares
print("Números pares da lista:")

for i in range(len(numeros)):

    if numeros[i] % 2 == 0:
        print(numeros[i])