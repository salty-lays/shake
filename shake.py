import pygame
import random

pygame.init()

width, height = 500, 300
screen = pygame.display.set_mode((width, height))

x, y = width // 2, height // 2
shake = 0

clock = pygame.time.Clock()
running = True

while running:

    clock.tick(60)
    screen.fill((0,0,0))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            shake = 15

    if shake > 0:
        offset_x = random.randint(-8,8)
        offset_y = random.randint(-8,8)
        shake -= 1
    else:
        offset_x = 0
        offset_y = 0

    pygame.draw.rect(screen,(255,0,0),(x+offset_x,y+offset_y,50,50))

    pygame.display.flip()

pygame.quit()
