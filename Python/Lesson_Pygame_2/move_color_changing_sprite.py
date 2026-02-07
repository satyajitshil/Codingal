import pygame

def main():
    pygame.init
    screen = pygame.display.set_mode((1000,1000))
    pygame.display.set_caption("Color Changing and Moving Sprite :)")

    colors = {
        'red' : pygame.Color('red'),
        'blue' : pygame.Color('blue'),
        'yellow' : pygame.Color('yellow'),
        'green' : pygame.Color('green'),
        'white' : pygame.Color('white')
    }

    current_color = colors['white']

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

        x = min(max(0, x), 1000 - sprite_length)
        y = min(max(0, y), 1000 - sprite_height)

        if x == 0: current_color = colors['blue']
        elif x == 1000 - sprite_length: current_color = colors['green']
        elif y == 0: current_color = colors['yellow']
        elif y == 1000 - sprite_height: current_color = colors['red']
        else: current_color = colors['white']

        screen.fill((0,0,0))
        pygame.draw.rect(screen, current_color, (x, y, sprite_length, sprite_height)) 

        pygame.display.flip()
        clock.tick(90)

    pygame.quit()  

if __name__ == "__main__":
    main()