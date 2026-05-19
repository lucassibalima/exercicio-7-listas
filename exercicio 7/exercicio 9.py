import random

# Criando a lista com as letras do alfabeto
alfabeto = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n',
    'o', 'p', 'q', 'r', 's', 't', 'u',
    'v', 'w', 'x', 'y', 'z'
]

# Embaralhando a lista
random.shuffle(alfabeto)

# Mostrando a lista embaralhada
print("Lista embaralhada:")
print(alfabeto)

# Escolhendo uma letra aleatória
letra = random.choice(alfabeto)

# Pedindo um palpite ao usuário
palpite = int(input(f"\nQual é a posição da letra '{letra}'? "))

# Verificando se acertou
if alfabeto[palpite] == letra:
    print("Você acertou!")
else:
    print("Você errou!")

    # Mostrando a posição correta
    posicao = alfabeto.index(letra)
    print("A posição correta era:", posicao)