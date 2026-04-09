import pygame
import sys

pygame.init()

# Setup window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mini Game Demo")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Player
player = pygame.Rect(400, 300, 50, 50)
speed = 5

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= speed
    if keys[pygame.K_RIGHT]:
        player.x += speed
    if keys[pygame.K_UP]:
        player.y -= speed
    if keys[pygame.K_DOWN]:
        player.y += speed

    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, player)
    pygame.display.flip()
    clock.tick(60)