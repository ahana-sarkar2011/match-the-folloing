import pygame
pygame.init()

WIDTH = 500
HEIGHT = 500


screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("red")

ludo = pygame.image.load("lesson 6-match the following/images/ludo.png")
ludoimgrect = pygame.Rect(100,100,80,80)
pygame.draw.rect(screen,"blue",ludoimgrect,3)
screen.blit(ludo,ludoimgrect)
pygame.display.update()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    pygame.display.update()