import pygame

def main():

    pygame.init
    screen = pygame.display.set_mode((1000,1000))
    pygame.display.set_caption("Moving Sprite :)")

    x,y = 30,30
    sprite_height, sprite_length = 60,60

    clock = pygame.time.Clock()

    done = False
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_UP]: y -= 3
        if pressed[pygame.K_DOWN]: y += 3
        if pressed[pygame.K_LEFT]: x -= 3
        if pressed[pygame.K_RIGHT]: x += 3


        
    done = False

    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
        pygame.display.flip()
        
        screen.fill((0,0,0))
        pygame.draw.rect(screen, (x, y, "yellow",sprite_length, sprite_height)) 
        pygame.draw.rect(screen, (x, y, "green",sprite_length, sprite_height)) 
        pygame.display.flip()
        clock.tick(90)


    pygame.quit()  

if __name__ == "__main__":
    main()