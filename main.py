import pygame
from sys import exit
from campagna import campagna

# FUNZIONI
        
# PYGAME

pygame.init()

screen = pygame.display.set_mode((960, 540)) #, pygame.RESIZABLE)
pygame.display.set_caption("Light & Darkness: Crystal Crash!")

clock = pygame.time.Clock()

proporzioni_finestra = 1

gioco = True

schermata_iniziale = True

# INIZIALIZZAZIONE VARIABILI ELEMENTI

play_surf_original = pygame.image.load("assets\\play_button_small.png").convert_alpha()
play_surf = pygame.transform.scale_by(play_surf_original, proporzioni_finestra * 3)
play_rect = play_surf.get_rect(center = (pygame.display.Info().current_w / 2, pygame.display.Info().current_h / 5 * 2))

options_surf_original = pygame.image.load("assets\\options_button_small.png").convert_alpha()
options_surf = pygame.transform.scale_by(options_surf_original, proporzioni_finestra * 3)
options_rect = options_surf.get_rect(center = (pygame.display.Info().current_w / 2, pygame.display.Info().current_h / 5 * 3))

quit_surf_original = pygame.image.load("assets\\quit_button_small.png").convert_alpha()
quit_surf = pygame.transform.scale_by(quit_surf_original, proporzioni_finestra * 3)
quit_rect = quit_surf.get_rect(center = (pygame.display.Info().current_w / 2, pygame.display.Info().current_h / 5 * 4))

campagna_surf_original = pygame.image.load("assets\\pause_button.png").convert_alpha()
campagna_surf = pygame.transform.scale_by(campagna_surf_original, proporzioni_finestra * 3)
campagna_rect = campagna_surf.get_rect(center = (pygame.display.Info().current_w / 3, pygame.display.Info().current_h / 5 * 2))

infinito_surf_original = pygame.image.load("assets\\pause_button.png").convert_alpha()
infinito_surf = pygame.transform.scale_by(infinito_surf_original, proporzioni_finestra * 3)
infinito_rect = infinito_surf.get_rect(center = (pygame.display.Info().current_w / 3 * 2, pygame.display.Info().current_h / 5 * 2))

mod3_surf_original = pygame.image.load("assets\\pause_button.png").convert_alpha()
mod3_surf = pygame.transform.scale_by(mod3_surf_original, proporzioni_finestra * 3)
mod3_rect = mod3_surf.get_rect(center = (pygame.display.Info().current_w / 3, pygame.display.Info().current_h / 5 * 4))

giornaliera_surf_original = pygame.image.load("assets\\pause_button.png").convert_alpha()
giornaliera_surf = pygame.transform.scale_by(giornaliera_surf_original, proporzioni_finestra * 3)
giornaliera_rect = giornaliera_surf.get_rect(center = (pygame.display.Info().current_w / 3 * 2, pygame.display.Info().current_h / 5 * 4))

# LOOP DI GIOCO

while gioco:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gioco = False
            pygame.quit()
            exit()
    
    if schermata_iniziale:
        screen.blit(play_surf, play_rect)
        screen.blit(options_surf, options_rect)
        screen.blit(quit_surf, quit_rect)
        
        if play_rect.collidepoint(pygame.mouse.get_pos()):
            if pygame.mouse.get_pressed()[0]:
                screen.fill((0, 0, 0))
                schermata_iniziale = False
                
        if quit_rect.collidepoint(pygame.mouse.get_pos()):
            if pygame.mouse.get_pressed()[0]:
                gioco = False
                pygame.quit()
                exit()
        
        # screen.fill((0, 255, 0))
        
    else:
        screen.blit(campagna_surf, campagna_rect)
        screen.blit(infinito_surf, infinito_rect)
        screen.blit(mod3_surf, mod3_rect)
        screen.blit(giornaliera_surf, giornaliera_rect)
        
        if campagna_rect.collidepoint(pygame.mouse.get_pos()):
            if pygame.mouse.get_pressed()[0]:
                screen.fill((0, 0, 0))
                campagna(screen, clock, proporzioni_finestra)
        
    pygame.display.flip()
    clock.tick(60)