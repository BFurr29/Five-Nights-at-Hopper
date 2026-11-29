import pygame
import random
from utilities import *

pygame.init()
pygame.mixer.init()
clock = pygame.time.Clock()

screen = pygame.display.set_mode((640, 640))
pygame.display.set_caption("Five Nights at Hopper")

title, title_rect, play, play_rect, end, end_rect = title_screen()
loss_title, loss_title_rect, loss_subtitle, loss_subtitle_rect = loss_screen()

left_desk, left_desk_rect = left_desk()
right_desk, right_desk_rect = right_desk()

hero = Hero(320, 520)
left_door = LeftDoor(50, 480)
right_door = RightDoor(590, 480)
computer = Computer(450, 480)
radio = Radio(190, 480)

title_music = pygame.mixer.Sound('title_music.mp3')
title_music.play(loops = -1)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if play_rect.collidepoint(mouse_pos):
                running = False
            if end_rect.collidepoint(mouse_pos):
                quit_game()
                
    screen.blit(draw_room(), (0,0))
    screen.blit(title, title_rect)
    screen.blit(play, play_rect)
    screen.blit(end, end_rect)
    
    pygame.display.flip()
    
title_music.stop()
start_ticks = pygame.time.get_ticks()

night = 1
last_clock_time = pygame.time.get_ticks()
game_time = 0
game_win = False
enemy = None
last_spawn_time = pygame.time.get_ticks()
spawn_interval = random.randint(0, 10000)
radio_active = False
last_radio_time = pygame.time.get_ticks()
radio_interval = random.randint(0, 20000)
cameras_active = False

gameplay_music = pygame.mixer.Sound('gameplay_music.mp3')
gameplay_music.play(loops = -1)
radio_sounds = pygame.mixer.Sound('radio.mp3')

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                if hero.rect.colliderect(left_door.rect) or hero.rect.colliderect(right_door.rect):
                    enemy = None
                    last_spawn_time = pygame.time.get_ticks()
                    spawn_interval = random.randint(0, 10000)
            if event.key == pygame.K_f:
                if hero.rect.colliderect(radio.rect) and radio_active:
                    radio_sounds.stop()
                    radio_active = False
                    last_radio_time = pygame.time.get_ticks()
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if cameras_active:
                cameras_active = False
            if computer.rect.collidepoint(mouse_pos):
                cameras_active = True
                                      
    current_time = pygame.time.get_ticks()
    if current_time - last_clock_time >= 10 * 1000:
        game_time += 1
        last_clock_time = current_time
    if enemy is None and current_time - last_spawn_time >= spawn_interval:
        spawn_x = random.choice([50, 590])
        enemy = Enemy(spawn_x, 480)
    if current_time - last_radio_time >= radio_interval:
        radio_sounds.play()
        radio_active = True
        last_radio_time = current_time
        radio_interval = random.randint(0, 20000)
       
    screen.blit(draw_room(), (0, 0))
    game_clock, game_clock_rect = draw_game_clock(game_time)
    screen.blit(game_clock, game_clock_rect)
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
    if radio_active:
        if current_time - last_radio_time >= 3000:
            running = False
    if cameras_active:
        screen.blit(draw_lab(), (0,0))
            
    if pygame.time.get_ticks() - start_ticks >= (60 * 1000):
        gameplay_music.stop()
        radio_sounds.stop()
        
        win = True
        night += 1
        if night > 5:
            game_win = True
            
        while win:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    quit_game()
                if game_win:
                    screen.blit(draw_room(), (0,0))
                    game_win_title, game_win_title_rect, game_win_subtitle, game_win_subtitle_rect = game_win_screen()
                    screen.blit(game_win_title, game_win_title_rect)
                    screen.blit(game_win_subtitle, game_win_subtitle_rect)
                    pygame.display.flip()
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        quit_game()
                        
                else:
                    screen.blit(draw_room(), (0,0))
                    win_title, win_title_rect, win_subtitle, win_subtitle_rect = win_screen(night)
                    screen.blit(win_title, win_title_rect)
                    screen.blit(win_subtitle, win_subtitle_rect)
                    pygame.display.flip()
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        start_ticks = pygame.time.get_ticks()
                        enemy = None
                        last_spawn_time = pygame.time.get_ticks()
                        spawn_interval = random.randint(0, int(10000/night))
                        radio_active = False
                        last_radio_time = pygame.time.get_ticks()
                        radio_interval = random.randint(0, int(20000/night))
                        gameplay_music.play(loops = -1)
                        game_time = 0
                        last_clock_time = pygame.time.get_ticks()
                        win = False

    clock.tick(60)
    pygame.display.flip()
    
gameplay_music.stop()

jumpscare = pygame.mixer.Sound('jumpscare.mp3')
jumpscare.play()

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