import pygame

SCALE_FACTOR = 1
GROWTH_RATE = 0.5

def draw_room():
    background = pygame.Surface((640,640))
    room = pygame.image.load("background.jpg")
    background.blit(room,(0,0))
    return background

def title_screen():
    my_title_font = pygame.font.Font("youmurdererbb_reg.ttf",100)
    title = my_title_font.render("Final Project", True, (0,0,0))
    title_rect = title.get_rect()
    title_rect.center = (320,300)
    my_subtitle_font = pygame.font.Font("youmurdererbb_reg.ttf",40)
    subtitle = my_subtitle_font.render("Press Spacebar to Begin", True, (0,0,0))
    subtitle_rect = subtitle.get_rect()
    subtitle_rect.center = (320,370)
    return title, title_rect, subtitle, subtitle_rect
    
def left_desk():
    left_desk = pygame.image.load("left_desk.png")
    left_desk_rect = left_desk.get_rect()
    left_desk_rect.center = (150, 450)
    return left_desk, left_desk_rect

def right_desk():
    right_desk = pygame.image.load("right_desk.png")
    right_desk_rect = right_desk.get_rect()
    right_desk_rect.center = (450, 450)
    return right_desk, right_desk_rect

class LeftDoor():
    
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("left_door.png")
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
    
    def draw_left_door(self, screen):
        screen.blit(self.image, self.rect)
        
class RightDoor():

    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("right_door.png")
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
    def draw_right_door(self, screen):
        screen.blit(self.image, self.rect)

class Computer():
    
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("computer.png")
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        
    def draw_computer(self, screen):
        screen.blit(self.image, self.rect)
        
class Radio():

    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("radio.png")
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
    
    def draw_radio(self, screen):
        screen.blit(self.image, self.rect)
        
class Hero():

    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("hero.png")
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        self.x = x
                
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.x -= 5
        if keys[pygame.K_d]:
            self.x += 5
                
            self.rect.centerx = self.x
            
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 640:
            self.rect.bottom = 640
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > 640:
            self.rect.right = 640
        
    def draw_hero(self, screen):
        screen.blit(self.image, self.rect)

class Enemy():

    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load('enemy1.png')
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        
    def update(self):
        dt = clock.tick(60)/1000
        SCALE_FACTOR = GROWTH_FACTOR * dt
        self.image = pygame.transfrom.scale_by(self.image, SCALE_FACTOR)
        self.rect = self.image.get_rect()
    
    def draw_enemy(self, screen):
        screen.blit(self.image, self.rect)

def quit_game():
    pygame.quit()
    exit(0)