# Criando a lista vazia
numeros = []

# Pedindo 3 números ao usuário
for i in range(3):
    numero = int(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)

# Mostrando a lista
print("\nLista digitada:")
print(numeros)