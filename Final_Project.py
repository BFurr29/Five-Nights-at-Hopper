import pygame
from utilities import *

pygame.init()
clock = pygame.time.Clock()

screen = pygame.display.set_mode((640, 640))
pygame.display.set_caption("Final Project")

title, title_rect, subtitle, subtitle_rect = title_screen()
left_desk, left_desk_rect = left_desk()
right_desk, right_desk_rect = right_desk()

hero = Hero(320, 450)
left_door = LeftDoor(50, 400)
right_door = RightDoor(450, 400)
computer = Computer(450, 420)
radio = Radio(50, 420)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    
    screen.blit(draw_room(), (0,0))
    screen.blit(title, title_rect)
    screen.blit(subtitle, subtitle_rect)
    
    pygame.display.flip()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
       
    screen.blit(draw_room(), (0,0))
    screen.blit(left_desk, left_desk_rect)
    screen.blit(right_desk, right_desk_rect)
    
    hero.draw_hero(screen)
    left_door.draw_left_door(screen)
    right_door.draw_right_door(screen)
    computer.draw_computer(screen)
    radio.draw_radio(screen)
    hero.update()
    
    clock.tick(60)
    pygame.display.flip()