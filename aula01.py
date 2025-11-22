#Aula 01: Criando uma janela
import pygame
from pygame.locals import *
from sys import exit
from random import randint

#Inicializar todas as funções e variáveis da biblioteca Pygame.
pygame.init()

#Aula 06: Música e Som
pygame.mixer.music.set_volume(0.1)                                               #Define o volume da música de fundo. 
musica_de_fundo = pygame.mixer.music.load('Streets of Rage 2 OST - Dreamer.mp3') #Armazena em uma variável a música de fundo
pygame.mixer.music.play(-1)                                                      #Essa função faz tocar a música e o -1 faz com 
#                                                                                 que a música seja tocada em loop.)

barulho_colisao = pygame.mixer.Sound('Mario Coin Sound - Sound Effect (HD).mp3') #Armazena em uma variável o barulho de colisão
barulho_colisao.set_volume(0.2)                                                    #Define o volume do barulho de colisão

#Criar objeto que vai ser a tela, definindo a largura e a altura respectivamente.
largura = 640
altura = 480

#Eixo x e Eixo y do retângulo vermelho dividido por 2 para que o objeto apareça no meio da tela.
x = int(largura/2)
y = int(altura/2)

#Uma variável que define a fonte, tamanho, se é negrito e se é itálico de um texto.
fonte = pygame.font.SysFont('gabriola', 40, False, False)

#Uma variável que armazena a quantidade de pontos.
pontos = 0

#Eixo x e Eixo y do retângulo azul com valores aleatórios com determinado intervalo.
x_azul = randint(40, 600)
y_azul = randint(50, 430)

tela = pygame.display.set_mode((largura, altura)) #Cria a tela do jogo.
pygame.display.set_caption("Jogo")                #Altera o nome da janela.
relogio = pygame.time.Clock()                     #Atribui o relogio a uma variável.

#Criar loop principal do jogo.
while True:                                                         #Todo Script do jogo precisa estar dentro do loop.
    relogio.tick(30)                                                #Define o FPS do jogo.
    tela.fill((0,0,0))                                              #Preenche a tela de preto.
    mensagem = f'Pontos: {pontos}'                                  #Cria uma mensagem com os pontos.
    texto_formatado = fonte.render(mensagem, True, (255, 255, 255)) #Renderiza o texto e armazena em uma variável.
    #                              Mensagem   AA     R    G    B    Mensagem, Anti aliasing, Cor do texto(RED, GREEN, BLUE)
    for event in pygame.event.get():                                #Loop para checar se ocorreu algum evento em cada iteração do loop
#                                                                    principal.
        if event.type == QUIT:                                      #Checar se o evento foi de fechar a tela.
            pygame.quit()
            exit()

#Aula 04: Controlando objetos
        #if event.type == KEYDOWN: Se pressionar qualquer tecla do teclado.
        #    if event.key == K_a:  Se pressionar a tecla 'a' | or event.key == K_LEFT para seta esquerda funcionar.
        #        x -= 20           Desloca o objeto para a esquerda.
        #    if event.key == K_d:  Se pressionar a tecla 'd' | or event.key == K_RIGHT para seta direita funcionar.
        #        x += 20           Desloca o objeto para a direita.
        #    if event.key == K_w:  Se pressionar a tecla 'w' | or event.key == K_UP para seta cima funcionar.
        #        y -= 20           Desloca o objeto para cima.
        #    if event.key == K_s:  Se pressionar a tecla 's' | or event.key == K_DOWN para seta baixo funcionar.
        #        y += 20           Desloca o objeto para baixo.

    #Esse script faz com que o objeto continue se movimentando caso não solte a tecla.
    if pygame.key.get_pressed()[K_a]: #Se pressionar a tecla 'a' | or event.key == K_LEFT para seta esquerda funcionar.
        x -= 20                       #Desloca o objeto para a esquerda.
    if pygame.key.get_pressed()[K_d]: #Se pressionar a tecla 'd' | or event.key == K_RIGHT para seta direita funcionar.
        x += 20                       #Desloca o objeto para a direita.
    if pygame.key.get_pressed()[K_w]: #Se pressionar a tecla 'w' | or event.key == K_UP para seta cima funcionar.
        y -= 20                       #Desloca o objeto para cima.
    if pygame.key.get_pressed()[K_s]: #Se pressionar a tecla 's' | or event.key == K_DOWN para seta baixo funcionar.
        y += 20                       #Desloca o objeto para baixo.

#Aula 02: Desenhando objetos
#Eixo X continua igual, eixo y é de cima para baixo, não de baixo para cima.
    ret_vermelho = pygame.draw.rect(tela, (255, 0, 0), (x, y, 40, 50)) #Desenha um retângulo veremlho na tela e armazena em uma variável.
#                                   Onde    R   G  B    X  Y   L   A    Eixo x, Eixo y, Largura, Altura.

    ret_azul = pygame.draw.rect(tela, (0, 0, 255), (x_azul, y_azul, 40, 50)) #Desenha um retângulo azul na tela e armazena em uma variável.
#                               Onde   R  G   B       X       Y      L   A    Eixo x, Eixo y, Largura, Altura.

#Aula 04: Colisões
    if ret_vermelho.colliderect(ret_azul): #Checa se os retângulos colidem entre si através da função colliderect.
        x_azul = randint(40, 600)          #Cria um novo valor aleatório para o eixo x do retângulo azul.
        y_azul = randint(50, 430)          #Cria um novo valor aleatório para o eixo y do retângulo azul.
        pontos += 1                        #Quanndo o retângulo vermelho colidir com o retângulo azul irá aumentar 1 ponto.
        barulho_colisao.play()             #Toca o barulho de colisão

#Aula 05: Gerando Textos
    tela.blit(texto_formatado, (0, 0))  #Coloca o texto na tela.
#                Mensagem       X  Y


#Aula 03: Movendo Objetos
#    if y >= altura: Isso faz o retangulo voltar para cima quando chegar no final da tela.
#        y = 0

#    y += 1 Isso faz com que o retângulo se movimente de cima para baixo automaticamente.


#    pygame.draw.circle(tela, (0, 0, 255), (300, 260), 40)   #Desenha um círculo azul na tela.
#                       Onde   R  G   B     X     Y     R     Eixo x, Eixo y, Raio.

#    pygame.draw.line(tela, (255, 255, 0), (390, 0), (390, 600), 5) #Desenha uma linha amarela na tela.
#                     Onde    R    G   B     X   Y     X    Y    E     Eixo x, Eixo y, Eixo x, Eixo y, Espessura.

    pygame.display.update() #A cada iteração do loop principal do jogo, essa função atualiza a tela do jogo.

