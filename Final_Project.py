import pygame
import random
from utilities import *

pygame.init()
clock = pygame.time.Clock()

screen = pygame.display.set_mode((640, 640))
pygame.display.set_caption("Final Project")

title, title_rect, subtitle, subtitle_rect = title_screen()
win_title, win_title_rect, win_subtitle, win_subtitle_rect = win_screen()
loss_title, loss_title_rect, loss_subtitle, loss_subtitle_rect = loss_screen()
left_desk, left_desk_rect = left_desk()
right_desk, right_desk_rect = right_desk()

hero = Hero(320, 520)
left_door = LeftDoor(50, 480)
right_door = RightDoor(590, 480)
computer = Computer(450, 480)
radio = Radio(190, 480)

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
    
enemy = None
last_spawn_time = pygame.time.get_ticks()
spawn_interval = random.randint(0, 10000)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
            
        if event.type == pygame.KEYDOWN and event.key == pygame.K_e:
            if hero.rect.colliderect(left_door.rect) or hero.rect.colliderect(right_door.rect):
                enemy = None
                last_spawn_time = pygame.time.get_ticks()
                spawn_interval = random.randint(0, 10000)
    
    if pygame.time.get_ticks() >= (5 * 60 * 1000):
            running = False
        
    current_time = pygame.time.get_ticks()
    if enemy is None and current_time - last_spawn_time >= spawn_interval:
        spawn_x = random.choice([50, 590])
        enemy = Enemy(spawn_x, 480)
       
    screen.blit(draw_room(), (0, 0))
    left_door.draw_left_door(screen)
    right_door.draw_right_door(screen)
    screen.blit(left_desk, left_desk_rect)
    screen.blit(right_desk, right_desk_rect)
    computer.draw_computer(screen)
    radio.draw_radio(screen)
    
    hero.draw_hero(screen)
    hero.update()
    
    if enemy is not None:
        enemy.draw_enemy(screen)
        enemy.update()
        if enemy.rect.width >= hero.rect.width:
            running = False
            
    clock.tick(60)
    pygame.display.flip()
    
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            quit_game()
    
    screen.blit(draw_room(), (0,0))
    screen.blit(loss_title, loss_title_rect)
    screen.blit(loss_subtitle, loss_subtitle_rect)
    
    pygame.display.flip()