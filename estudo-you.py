

def mostra_tabuleiro(tab):
    for linha in tab:
        print(' | ' .join(linha))

def verificar_vitoria(tab, jogador):
    for i in range(3):
        if tab[i][0] == jogador and tab [i][1] == jogador and tab [i][2] == jogador:
            return True
        
    for i in range(3):
        if tab[0][i] == jogador and tab [1][i] == jogador and tab [2][i] == jogador:
            return True
        
    if tab[0][0] == jogador and tab[1][1] == jogador and tab [2][2] == jogador:
     return True

    if tab [0][2] == jogador and tab[1][1] == jogador and tab [2][0] == jogador:
     return True


    return False

def verificar_empate(tab):
    for linha in tab:
        for posicao in linha:
            if posicao not in ['♡','★']:
                return False
    return True


tabuleiro = [['1','2','3'], 
             ['4','5','6'], 
             ['7', '8','9']]

jogador_atual = '♡'

for rodada in range(9):
    mostra_tabuleiro(tabuleiro)
    escolha = input(f'jogador {jogador_atual}, escolha uma posição (1-9): ')
    pos = int(escolha) - 1
    linha, coluna = pos // 3, pos % 3

    if tabuleiro[linha][coluna] in ['♡','★']:
        print('posição já ocupada. Tente outra')
        continue 
    tabuleiro[linha][coluna] = jogador_atual

    if verificar_vitoria(tabuleiro,jogador_atual):
        mostra_tabuleiro(tabuleiro)
        print(f'jogador {jogador_atual} Venceu!')
        break

    if verificar_empate(tabuleiro):
        mostra_tabuleiro(tabuleiro)
        print('o jogo terminou em EMPATE!')
        break

    if jogador_atual == '♡':
         jogador_atual = '★'
    else:
        jogador_atual = '♡'

