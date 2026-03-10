import pygame, random, time, os

pygame.init()
tela = pygame.display.set_mode((600, 400))
preto = (0, 0, 0)
roxo = (128, 0, 128)
rosa_bb = (255, 182, 193)
branco = (255, 255, 255)

jogador = pygame.Rect(300, 200, 30, 30)
pos_x = float(jogador.x)
pos_y = float(jogador.y)

maca = pygame.Rect(random.randint(0, 570), random.randint(0, 370), 30, 30)

velocidade = 5
pontos = 0
inicio = time.time()
tempo_limite = 30
fonte = pygame.font.Font(None, 36)
rodando = True
clock = pygame.time.Clock()

# Carregar recorde
recorde_arquivo = "recorde.txt"
if os.path.exists(recorde_arquivo):
    with open(recorde_arquivo, "r") as f:
        recorde = int(f.read())
else:
    recorde = 0

while rodando:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            rodando = False

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        pos_x -= velocidade
    if teclas[pygame.K_RIGHT]:
        pos_x += velocidade
    if teclas[pygame.K_UP]:
        pos_y -= velocidade
    if teclas[pygame.K_DOWN]:
        pos_y += velocidade

    jogador.x = int(pos_x)
    jogador.y = int(pos_y)

    if jogador.colliderect(maca):
        pontos += 1
        maca.x = random.randint(0, 570)
        maca.y = random.randint(0, 370)

    if jogador.x < 0 or jogador.x > 570 or jogador.y < 0 or jogador.y > 370:
        rodando = False

    segundos = time.time() - inicio
    if segundos > tempo_limite:
        rodando = False

    tela.fill(rosa_bb)
    pygame.draw.rect(tela, preto, jogador)
    pygame.draw.ellipse(tela, roxo, maca)

    texto = fonte.render(f'Pontos: {pontos}  Tempo: {int(tempo_limite - segundos)}', True, preto)
    tela.blit(texto, (10, 10))

    pygame.display.update()
    clock.tick(60)

# Verificar se bateu recorde
bateu_recorde = False
if pontos > recorde:
    recorde = pontos
    bateu_recorde = True
    with open(recorde_arquivo, "w") as f:
        f.write(str(recorde))

# Tela final
tela_final = True
while tela_final:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            tela_final = False

    tela.fill(rosa_bb)
    texto1 = fonte.render(f'Fim de jogo! Pontos: {pontos}', True, preto)
    tela.blit(texto1, (150, 150))
    
    if bateu_recorde:
        texto2 = fonte.render('Você bateu o recorde! 🎉', True, preto)
        tela.blit(texto2, (120, 200))
    else:
        texto3 = fonte.render(f'Recorde atual: {recorde}', True, preto)
        tela.blit(texto3, (150, 200))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
