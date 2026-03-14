import pygame, random

screen_height, screen_width = 400,400
speed = 5
font_size = 73

pygame.init()
background_image = pygame.transform.scale(pygame.image.load("terraria.jpg"), (screen_height, screen_width))

font = pygame.font.SysFont("Lobster", font_size)

class Sprite(pygame.sprite.Sprite): 
    def __init__(self, color, height, width): 
        super().__init__() 
        self.image = pygame.Surface([width, height]) 
        self.image.fill( pygame.Color('dodgerblue')) 
        # Background color of sprite 
        pygame.draw.rect(self.image, color, pygame.Rect(0, 0, width, height)) 
        self.rect = self.image.get_rect() 
    def move(self, x_change, y_change): 
        self.rect.x = max( min(self.rect.x + x_change, screen_width - self.rect.width), 0) 
        self.rect.y = max( min(self.rect.y + y_change, screen_height - self.rect.height), 0) 
            # Setup 
screen = pygame.display.set_mode((screen_width, screen_height)) 
pygame.display.set_caption("Sprite Collision") 
all_sprites = pygame.sprite.Group()

sprite1 = Sprite(pygame.Color("Black"), 20 ,30)
sprite1.rect.x, sprite1.rect.y = random.randint(0, screen_height - sprite1.rect.height),random.randint(0, screen_width - sprite1.rect.width)
all_sprites.add(sprite1)

sprite2 = Sprite(pygame.Color("Red"), 20 ,30)
sprite2.rect.x, sprite2.rect.y = random.randint(0, screen_height - sprite1.rect.height), random.randint(0, screen_width - sprite1.rect.width)
all_sprites.add(sprite2)


# Game loop control variables
running, won = True, False
clock = pygame.time.Clock()

# Main game loop
while running: 
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN
                                         and event.key == pygame.K_x):
            running = False

# Game loop control variables
running, won = True, False
clock = pygame.time.Clock()

# Main game loop
while running: 
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN
                                         and event.key == pygame.K_x):
            running = False
        sprite1.update(Sprite(pygame.Color(random("Red","Orange","Blue","Green","Purple"))))
    if not won:
        keys = pygame.key.get_pressed()
        x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * speed
        y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * speed
        sprite1.move(x_change, y_change)

        if sprite1.rect.colliderect(sprite2.rect):
            all_sprites.remove(sprite2)
            won = True
    screen.blit(background_image, (0,0))
    all_sprites.draw(screen)
    
        
    pygame.display.flip()

    clock.tick(90)

pygame.quit() 
        
pygame.display.flip()

clock.tick(90)

pygame.quit() 