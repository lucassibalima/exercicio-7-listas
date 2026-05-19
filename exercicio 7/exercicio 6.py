# Criando as listas
pares = []
impares = []

# Separando números pares e ímpares
for i in range(1, 11):

    if i % 2 == 0:
        pares.append(i)

    else:
        impares.append(i)

# Juntando as duas listas
numeros = pares + impares

# Mostrando os resultados
print("Lista de pares:", pares)
print("Lista de ímpares:", impares)
print("Terceira lista:", numeros)