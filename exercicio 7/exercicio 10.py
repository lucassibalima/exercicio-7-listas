# Criando o tabuleiro
tabuleiro = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

# Jogador inicial
jogador = "X"

# Número de jogadas
jogadas = 0

# Função para mostrar o tabuleiro
def mostrarTabuleiro():
    print("\n")
    for linha in tabuleiro:
        print(linha[0], "|", linha[1], "|", linha[2])
    print("\n")

# Loop principal do jogo
while jogadas < 9:

    mostrarTabuleiro()

    print("Jogador:", jogador)

    # Escolhendo linha e coluna
    linha = int(input("Digite a linha (0, 1 ou 2): "))
    coluna = int(input("Digite a coluna (0, 1 ou 2): "))

    # Verificando se a posição está vazia
    if tabuleiro[linha][coluna] == " ":

        tabuleiro[linha][coluna] = jogador
        jogadas += 1

        # Verificando vitória
        if (
            # Linhas
            (tabuleiro[0][0] == jogador and tabuleiro[0][1] == jogador and tabuleiro[0][2] == jogador) or
            (tabuleiro[1][0] == jogador and tabuleiro[1][1] == jogador and tabuleiro[1][2] == jogador) or
            (tabuleiro[2][0] == jogador and tabuleiro[2][1] == jogador and tabuleiro[2][2] == jogador) or

            # Colunas
            (tabuleiro[0][0] == jogador and tabuleiro[1][0] == jogador and tabuleiro[2][0] == jogador) or
            (tabuleiro[0][1] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][1] == jogador) or
            (tabuleiro[0][2] == jogador and tabuleiro[1][2] == jogador and tabuleiro[2][2] == jogador) or

            # Diagonais
            (tabuleiro[0][0] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][2] == jogador) or
            (tabuleiro[0][2] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][0] == jogador)
        ):

            mostrarTabuleiro()
            print("Jogador", jogador, "venceu!")
            break

        # Trocando jogador
        if jogador == "X":
            jogador = "O"
        else:
            jogador = "X"

    else:
        print("Posição já ocupada!")

# Verificando empate
if jogadas == 9:
    mostrarTabuleiro()
    print("Empate!")