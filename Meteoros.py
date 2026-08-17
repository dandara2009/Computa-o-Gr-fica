import pygame
import random
import sys

pygame.init()

LARGURA_TELA = 700
ALTURA_TELA = 500
FPS = 60

tela = pygame.display.set_mode(
    (LARGURA_TELA, ALTURA_TELA)
)

pygame.display.set_caption("Desviador de Meteoros")

relogio = pygame.time.Clock()

PRETO = (10, 10, 30)
BRANCO = (255, 255, 255)
AZUL = (50, 180, 255)
ROXO = (180, 80, 255)
VERMELHO = (255, 70, 70)
VERDE = (50, 255, 120)
AMARELO = (255, 220, 50)

fonte = pygame.font.SysFont("arial", 25)
fonte_titulo = pygame.font.SysFont(
    "arial", 45, bold=True
)

ARQUIVO_RECORDE = "recorde.txt"


def carregar_recorde():

    try:
        with open(ARQUIVO_RECORDE, "r") as arquivo:
            return int(arquivo.read())

    except:
        return 0


def salvar_recorde(novo_recorde):

    with open(ARQUIVO_RECORDE, "w") as arquivo:
        arquivo.write(str(novo_recorde))


recorde = carregar_recorde()

class Jogador:

    def __init__(self):

        self.largura = 50
        self.altura = 35

        self.x = LARGURA_TELA // 2
        self.y = ALTURA_TELA - 70

        self.velocidade = 7

        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.largura,
            self.altura
        )

    def mover(self, teclas):

        if teclas[pygame.K_LEFT]:
            self.x -= self.velocidade

        if teclas[pygame.K_RIGHT]:
            self.x += self.velocidade

        self.x = max(
            0,
            min(
                self.x,
                LARGURA_TELA - self.largura
            )
        )

        self.rect.x = self.x
        self.rect.y = self.y

    def desenhar(self, superficie):

        pygame.draw.polygon(
            superficie,
            AZUL,
            [
                (self.x + 25, self.y),
                (self.x, self.y + 35),
                (self.x + 50, self.y + 35)
            ]
        )

class Meteoro:

    def __init__(self, velocidade):

        self.tamanho = random.randint(20, 35)

        self.x = random.randint(
            0,
            LARGURA_TELA - self.tamanho
        )

        self.y = -self.tamanho

        self.velocidade = velocidade

    def mover(self):

        self.y += self.velocidade

    def desenhar(self, superficie):

        pygame.draw.rect(
            superficie,
            ROXO,
            (
                self.x,
                self.y,
                self.tamanho,
                self.tamanho
            )
        )

    def get_hitbox(self):

        return pygame.Rect(
            self.x,
            self.y,
            self.tamanho,
            self.tamanho
        )

class PowerUp:

    def __init__(self):

        self.tamanho = 25

        self.x = random.randint(
            0,
            LARGURA_TELA - self.tamanho
        )

        self.y = -self.tamanho

        self.velocidade = 4

    def mover(self):

        self.y += self.velocidade

    def desenhar(self, superficie):

        pygame.draw.circle(
            superficie,
            VERDE,
            (
                self.x + self.tamanho // 2,
                self.y + self.tamanho // 2
            ),
            self.tamanho // 2
        )

        texto = fonte.render(
            "+",
            True,
            PRETO
        )

        superficie.blit(
            texto,
            (
                self.x + 6,
                self.y - 2
            )
        )

    def get_hitbox(self):

        return pygame.Rect(
            self.x,
            self.y,
            self.tamanho,
            self.tamanho
        )

def criar_estrelas():

    estrelas = []

    for i in range(70):

        x = random.randint(
            0,
            LARGURA_TELA
        )

        y = random.randint(
            0,
            ALTURA_TELA
        )

        estrelas.append((x, y))

    return estrelas


def desenhar_fundo(estrelas):

    tela.fill(PRETO)

    for x, y in estrelas:

        pygame.draw.circle(
            tela,
            BRANCO,
            (x, y),
            1
        )

def menu():

    while True:

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_1:
                    return 4

                if evento.key == pygame.K_2:
                    return 6

                if evento.key == pygame.K_3:
                    return 8

        tela.fill(PRETO)

        titulo = fonte_titulo.render(
            "DESVIADOR DE METEOROS",
            True,
            AZUL
        )

        tela.blit(
            titulo,
            (
                LARGURA_TELA // 2 -
                titulo.get_width() // 2,
                70
            )
        )

        texto1 = fonte.render(
            "1 - Fácil",
            True,
            BRANCO
        )

        texto2 = fonte.render(
            "2 - Médio",
            True,
            AMARELO
        )

        texto3 = fonte.render(
            "3 - Difícil",
            True,
            VERMELHO
        )

        tela.blit(
            texto1,
            (280, 190)
        )

        tela.blit(
            texto2,
            (280, 240)
        )

        tela.blit(
            texto3,
            (280, 290)
        )

        texto_recorde = fonte.render(
            f"Recorde: {recorde}",
            True,
            VERDE
        )

        tela.blit(
            texto_recorde,
            (
                LARGURA_TELA // 2 -
                texto_recorde.get_width() // 2,
                370
            )
        )

        instrucoes = fonte.render(
            "Escolha uma dificuldade",
            True,
            BRANCO
        )

        tela.blit(
            instrucoes,
            (
                LARGURA_TELA // 2 -
                instrucoes.get_width() // 2,
                420
            )
        )

        pygame.display.flip()

        relogio.tick(FPS)
def jogar(velocidade_meteoro):

    jogador = Jogador()

    meteoros = []
    powerups = []

    vidas = 3

    pontuacao = 0

    contador = 0
    contador_powerup = 0

    estrelas = criar_estrelas()

    jogando = True

    while jogando:
        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:

                pygame.quit()
                sys.exit()

        teclas = pygame.key.get_pressed()

        jogador.mover(teclas)
        
        contador += 1

        if contador >= 35:

            meteoros.append(
                Meteoro(
                    velocidade_meteoro
                )
            )

            contador = 0
        contador_powerup += 1

        if contador_powerup >= 400:

            powerups.append(
                PowerUp()
            )

            contador_powerup = 0

        for meteoro in meteoros[:]:

            meteoro.mover()

            if meteoro.get_hitbox().colliderect(
                    jogador.rect):

                meteoros.remove(meteoro)

                vidas -= 1
                if vidas <= 0:

                    jogando = False

                continue

            if meteoro.y > ALTURA_TELA:

                meteoros.remove(meteoro)

                pontuacao += 1
        for powerup in powerups[:]:

            powerup.mover()

            if powerup.get_hitbox().colliderect(
                    jogador.rect):

                powerups.remove(powerup)

                pontuacao += 5
            elif powerup.y > ALTURA_TELA:

                powerups.remove(powerup)

        desenhar_fundo(estrelas)

        jogador.desenhar(tela)

        for meteoro in meteoros:

            meteoro.desenhar(tela)

        for powerup in powerups:

            powerup.desenhar(tela)

        texto_pontos = fonte.render(
            f"Pontos: {pontuacao}",
            True,
            BRANCO
        )

        texto_vidas = fonte.render(
            f"Vidas: {vidas}",
            True,
            BRANCO
        )

        tela.blit(
            texto_pontos,
            (15, 15)
        )

        tela.blit(
            texto_vidas,
            (15, 45)
        )

        pygame.display.flip()

        relogio.tick(FPS)

    tela_game_over(pontuacao)

def tela_game_over(pontuacao):

    global recorde

    if pontuacao > recorde:

        recorde = pontuacao

        salvar_recorde(recorde)

    esperando = True

    while esperando:

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:

                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_r:

                    esperando = False

                if evento.key == pygame.K_ESCAPE:

                    pygame.quit()
                    sys.exit()

        tela.fill(PRETO)

        titulo = fonte_titulo.render(
            "GAME OVER",
            True,
            VERMELHO
        )

        tela.blit(
            titulo,
            (
                LARGURA_TELA // 2 -
                titulo.get_width() // 2,
                100
            )
        )
        pontos = fonte.render(
            f"Pontuação: {pontuacao}",
            True,
            BRANCO
        )

        tela.blit(
            pontos,
            (
                LARGURA_TELA // 2 -
                pontos.get_width() // 2,
                190
            )
        )
        texto_recorde = fonte.render(
            f"Recorde: {recorde}",
            True,
            VERDE
        )

        tela.blit(
            texto_recorde,
            (
                LARGURA_TELA // 2 -
                texto_recorde.get_width() // 2,
                235
            )
        )
        reiniciar = fonte.render(
            "Pressione R para jogar novamente",
            True,
            AMARELO
        )

        tela.blit(
            reiniciar,
            (
                LARGURA_TELA // 2 -
                reiniciar.get_width() // 2,
                310
            )
        )

        sair = fonte.render(
            "Pressione ESC para sair",
            True,
            BRANCO
        )

        tela.blit(
            sair,
            (
                LARGURA_TELA // 2 -
                sair.get_width() // 2,
                350
            )
        )

        pygame.display.flip()

        relogio.tick(FPS)
while True:
    velocidade = menu()
    jogar(velocidade)