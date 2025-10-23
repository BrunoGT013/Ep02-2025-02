def define_posicoes(linha, coluna, orientacao, tamanho):
    posicoes = []
    if orientacao == "vertical":
        for i in range(tamanho):
            posicoes.append([linha + i, coluna])
    elif orientacao == "horizontal":
        for i in range(tamanho):
            posicoes.append([linha, coluna + i])
    return posicoes

def preenche_frota(frota, nome_navio, linha, coluna, orientacao, tamanho):
    posicoes = define_posicoes(linha, coluna, orientacao, tamanho)
    if nome_navio not in frota:
        frota[nome_navio] = []
    frota[nome_navio].append(posicoes)
    return frota

def faz_jogada(tabuleiro, linha, coluna):
    if tabuleiro[linha][coluna] == 1:
        tabuleiro[linha][coluna] = 'X'
    else:
        tabuleiro[linha][coluna] = '-'
    return tabuleiro
def posiciona_frota(frota):
    tabuleiro = [[0 for _ in range(10)] for _ in range(10)]
    for lista_navios in frota.values():
        for navio in lista_navios:
            for pos in navio:
                linha, coluna = pos
                tabuleiro[linha][coluna] = 1
    return tabuleiro
def afundados(frota, tabuleiro):
    contador = 0
    for lista_navios in frota.values():
        for navio in lista_navios:
            if all(tabuleiro[linha][coluna] == 'X' for linha, coluna in navio):
                contador += 1
    return contador
def posicao_valida(frota, linha, coluna, orientacao, tamanho):
    posicoes = define_posicoes(linha, coluna, orientacao, tamanho)
    for l, c in posicoes:
        if l < 0 or l > 9 or c < 0 or c > 9:
            return False
    for lista_navios in frota.values():
        for navio in lista_navios:
            for p in navio:
                if p in posicoes:
                    return False
    return True
