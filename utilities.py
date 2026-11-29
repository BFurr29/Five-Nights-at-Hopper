import pygame
import random

def draw_room():
    background = pygame.Surface((640,640))
    room = pygame.image.load("background.png")
    background.blit(room,(0,0))
    return background

def draw_lab():
    lab_background = pygame.Surface((640,640))
    lab_room = pygame.image.load("lab.png")
    lab_background.blit(lab_room,(0,0))
    return lab_background

def draw_game_clock(game_time):
    my_game_clock_font = pygame.font.Font("youmurdererbb_reg.ttf",30)
    game_clock = my_game_clock_font.render(f"0{game_time}00", True, (0,0,0))
    game_clock_rect = game_clock.get_rect()
    game_clock_rect.center = (600,30)
    return game_clock, game_clock_rect
    
def title_screen():
    my_title_font = pygame.font.Font("youmurdererbb_reg.ttf",95)
    title = my_title_font.render("Five Nights at Hopper", True, (0,0,0))
    title_rect = title.get_rect()
    title_rect.center = (320,280)
    my_play_font = pygame.font.Font("youmurdererbb_reg.ttf",50)
    play = my_play_font.render("Continue", True, (0,0,0))
    play_rect = play.get_rect()
    play_rect.center = (320,420)
    my_end_font = pygame.font.Font("youmurdererbb_reg.ttf",50)
    end = my_end_font.render("Quit", True, (0,0,0))
    end_rect = end.get_rect()
    end_rect.center = (320,480)
    return title, title_rect, play, play_rect, end, end_rect

def win_screen(night):
    my_win_font = pygame.font.Font("youmurdererbb_reg.ttf",120)
    win_title = my_win_font.render("You Survived", True, (0,0,0))
    win_title_rect = win_title.get_rect()
    win_title_rect.center = (320,280)
    my_win_subtitle_font = pygame.font.Font("youmurdererbb_reg.ttf",50)
    win_subtitle = my_win_subtitle_font.render(f"Press Spacebar to Continue to Night {night}", True, (0,0,0))
    win_subtitle_rect = win_subtitle.get_rect()
    win_subtitle_rect.center = (320,420)
    return win_title, win_title_rect, win_subtitle, win_subtitle_rect

def loss_screen():
    my_loss_title_font = pygame.font.Font("youmurdererbb_reg.ttf",120)
    loss_title = my_loss_title_font.render("You Died", True, (0,0,0))
    loss_title_rect = loss_title.get_rect()
    loss_title_rect.center = (320,280)
    my_loss_subtitle_font = pygame.font.Font("youmurdererbb_reg.ttf",50)
    loss_subtitle = my_loss_subtitle_font.render("Press Spacebar to Exit", True, (0,0,0))
    loss_subtitle_rect = loss_subtitle.get_rect()
    loss_subtitle_rect.center = (320,420)
    return loss_title, loss_title_rect, loss_subtitle, loss_subtitle_rect

def game_win_screen():
    my_game_win_font = pygame.font.Font("youmurdererbb_reg.ttf",120)
    game_win_title = my_game_win_font.render("You Win", True, (0,0,0))
    game_win_title_rect = game_win_title.get_rect()
    game_win_title_rect.center = (320,280)
    my_game_win_subtitle_font = pygame.font.Font("youmurdererbb_reg.ttf",50)
    game_win_subtitle = my_game_win_subtitle_font.render(f"Press Spacebar to Exit", True, (0,0,0))
    game_win_subtitle_rect = game_win_subtitle.get_rect()
    game_win_subtitle_rect.center = (320,420)
    return game_win_title, game_win_title_rect, game_win_subtitle, game_win_subtitle_rect
    
def left_desk():
    left_desk = pygame.image.load("left_desk.png")
    left_desk_rect = left_desk.get_rect()
    left_desk_rect.center = (190, 480)
    return left_desk, left_desk_rect

def right_desk():
    right_desk = pygame.image.load("right_desk.png")
    right_desk_rect = right_desk.get_rect()
    right_desk_rect.center = (450, 480)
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
            self.x -= 3
        if keys[pygame.K_d]:
            self.x += 3
                
        self.rect.centerx = self.x
            
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > 640:
            self.rect.right = 640
        
    def draw_hero(self, screen):
        screen.blit(self.image, self.rect)

class Enemy():

    def __init__(self, x, y):
        super().__init__()
        image_number = random.randint(1,4)
        if image_number == 1:
            self.original_image = pygame.image.load('enemy1.png').convert_alpha()
        elif image_number == 2:
            self.original_image = pygame.image.load('enemy2.png').convert_alpha()
        elif image_number == 3:
            self.original_image = pygame.image.load('enemy3.png').convert_alpha()
        else:
            self.original_image = pygame.image.load('enemy4.png').convert_alpha()
        self.scale_multiplier = 1
        self.image = self.original_image
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
    def update(self):
        self.scale_multiplier += 0.015
        old_center = self.rect.center
        self.image = pygame.transform.smoothscale_by(self.original_image, self.scale_multiplier)
        self.rect = self.image.get_rect()
        self.rect.center = old_center
    
    def draw_enemy(self, screen):
        screen.blit(self.image, self.rect)

def quit_game():
    pygame.quit()
    exit(0)