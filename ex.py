from pygame.locals import *
import pygame

WIDHT, HEIGHT, FPS = 500, 400, 60
BLACK = (13, 13, 13)

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDHT, HEIGHT))
pygame.display.set_caption("Título do Game")
clock = pygame.time.Clock()

running = True
while running:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(BLACK)
    pygame.display.flip()
pygame.quit()
    