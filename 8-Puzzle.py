# PRG047 - Processo seletivo programação

# Bibliotecas que serão usadas
import pygame
from random import randint
from time import sleep

pygame.init()

# Constantes da tela
LARGURA = 720
ALTURA = 720

# Cores
BRANCO = (245, 245, 240)
BEGE = (245, 222, 179)
CINZA = (200, 200, 200)
PRETO = (0, 0, 0)

# Inicializa tela
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("8-Puzzle")

# Tela de abertura
continuar = pygame.Rect(300,360,120,45)
tela.fill(BRANCO)
fonte = pygame.font.SysFont(None, 60)
tela.blit(fonte.render("Utilize as setas do teclado", True, PRETO), (100,260))
tela.blit(fonte.render("para controlar o jogo", True, PRETO), (150,300))
fonte = pygame.font.SysFont(None, 30)
pygame.draw.rect(tela,CINZA,continuar)
tela.blit(fonte.render("continuar", True, PRETO), (312,375))
pygame.display.flip()

# Funcionamento da abertura
run = True
fechar = False
while run:
    for evento in pygame.event.get():
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if continuar.collidepoint(evento.pos):
                run = False

        if evento.type == pygame.QUIT:
            fechar = True
            run=False

# Caso a pessoa clique no X para fechar a janela
if fechar == True:
    pygame.quit()
    exit()


# Define a disposição das caixas
caixa=[pygame.Rect(90,90,180,180),pygame.Rect(270,90,180,180),pygame.Rect(450,90,180,180),
       pygame.Rect(90,270,180,180),pygame.Rect(270,270,180,180),pygame.Rect(450,270,180,180),
       pygame.Rect(90,450,180,180),pygame.Rect(270,450,180,180),pygame.Rect(450,450,180,180)]

# Define a vitória
vitoria = [[1,2,3],[4,5,6],[7,8,0]]
vitoria_lista = [1,2,3,4,5,6,7,8,0]

# Redefinição da fonte, para o setup
fonte = pygame.font.SysFont(None, 200)

# Colocação dos números (randint)
valido = False
while valido==False: #até achar sequência válida 
    tela.fill(BRANCO)
    for i in range (9): #colocando as caixas
        pygame.draw.rect(tela,BEGE,caixa[i])
        pygame.draw.rect(tela,PRETO,caixa[i],3)
    numero = 1
    caixa_vazia = randint(0,8) #sorteia a caixa que ficará sem número
    inversao = 0
    sorteados = []
    posicoes_num = [0,0,0,0,0,0,0,0,0]
    for i in range (8):
        caixa_sorteada = caixa_vazia

        while (caixa_sorteada == caixa_vazia) or (caixa_sorteada in sorteados): #dispondo os números nas caixas restantes
            caixa_sorteada = randint(0,8)
        
        sorteados.append(caixa_sorteada)

        posicoes_num[caixa_sorteada] = numero #salvando a ordem dos números

        tela.blit(fonte.render(str(numero), True, PRETO), ((caixa[caixa_sorteada].left+55),(caixa[caixa_sorteada].top+30)))

        numero +=1
    
    for i in range(9): #verifica se a seguência sorteada é válida
        j=i+1
        while j<=8:
            if (posicoes_num[i] != 0) and (posicoes_num[j] != 0):
                if posicoes_num[i]>posicoes_num[j]:
                    inversao+=1
            j+=1

    if (inversao%2 == 0) and (posicoes_num!=vitoria_lista):
        valido=True

pygame.display.flip()
    
# Transformando a lista de posições em matriz de posições
m_posicoes = [[0,0,0],[0,0,0],[0,0,0]]
k=0
for i in range(3):
    for j in range(3):
        m_posicoes[i][j]=posicoes_num[k]
        k+=1


# Funções que serão chamadas durante o jogo

# Verifica se houve vitória
def GanhouJogo():
    if m_posicoes == vitoria: #compara o cenário atual com o padrão de vitória
        sleep(2)
        tela.fill(BRANCO)
        fonte = pygame.font.SysFont(None, 60)
        tela.blit(fonte.render("Fim de jogo, parabéns!", True, PRETO), (135,300))
        pygame.display.flip()
        sleep(2)
        pygame.quit() #encerra tudo
        exit()

# Identifica a movimentação, e se possível, atualiza a matriz de posições
def Movimentacao():
    for i in range(3):
        for j in range(3):
            if m_posicoes[i][j]==0: #proucura o espaço vazio, para guiar a movimentação
                i_zero=i
                j_zero=j

    if evento.key == pygame.K_UP: #realiza a movimentação, se possível, conforme a tecla precionada
        if i_zero+1 < 3:
            m_posicoes[i_zero][j_zero]=m_posicoes[i_zero+1][j_zero]
            m_posicoes[i_zero+1][j_zero]=0

    elif evento.key == pygame.K_DOWN:
        if i_zero-1 >= 0:
            m_posicoes[i_zero][j_zero]=m_posicoes[i_zero-1][j_zero]
            m_posicoes[i_zero-1][j_zero]=0

    elif evento.key == pygame.K_RIGHT:
        if j_zero-1 >= 0:
            m_posicoes[i_zero][j_zero]=m_posicoes[i_zero][j_zero-1]
            m_posicoes[i_zero][j_zero-1]=0

    elif evento.key == pygame.K_LEFT:
        if j_zero+1 < 3:
            m_posicoes[i_zero][j_zero]=m_posicoes[i_zero][j_zero+1]
            m_posicoes[i_zero][j_zero+1]=0

# Atualiza a tela para o usuário ver a sua movimentação
def AtualizaTela():
    tela.fill(BRANCO)
    for i in range (9): #desenho das caixas
        pygame.draw.rect(tela,BEGE,caixa[i])
        pygame.draw.rect(tela,PRETO,caixa[i],3)

    k=0
    for i in range(3):
        for j in range(3): #posicionamento dos números
            if m_posicoes[i][j]!=0:
                tela.blit(fonte.render(str(m_posicoes[i][j]), True, PRETO), ((caixa[k].left+55),(caixa[k].top+30)))
            k+=1

    pygame.display.flip()
    
# Loop principal
run = True
while run:
    for evento in pygame.event.get(): #jogo
        if evento.type == pygame.KEYDOWN: #se tecla prescionada
            Movimentacao()
            AtualizaTela()
            GanhouJogo()

        if evento.type == pygame.QUIT: #caso a pessoa clique no X para fechar a janela
            run=False

pygame.quit() #encerra tudo, caso chegue aqui