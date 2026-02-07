import pygame

pygame.init

screen = pygame.display.set_mode((1000,1000))

screen.fill((0,0,0))

pygame.draw.circle(screen, (0,255,200), (300,300), 50)

pygame.draw.circle(screen, (0,255,200), (100,100), 50, 3)

pygame.display.update()

done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()



