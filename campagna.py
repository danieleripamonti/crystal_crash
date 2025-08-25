import pygame
from sys import exit

def carica_mappa(path, info_mappa):
    avanti = False
    try:
        f = open(path, "r", encoding="utf-8")
        avanti = True
    except FileNotFoundError:
        print("file non trovato")
        
    if avanti:
        ind = 0
        for i in f:
            if ind == 0:
                info_mappa[0] = int(i.strip())
            else:
                info_mappa[1] += i.replace("\n", "|")
            ind += 1

        f.close()

def campagna(screen, clock, proporzioni_finestra):
    gioco = True
    seleziona_livello = True
    info_mappa = [0, ""]
    
    # inizializza freccia a sinistra
    # inizializza freccia a destra
    
    riquadro_surf_original = pygame.image.load("assets\\level_tab.png").convert_alpha()
    riquadro_surf = pygame.transform.scale_by(riquadro_surf_original, proporzioni_finestra * 2)
    riquadro_rect = riquadro_surf.get_rect(center = (pygame.display.Info().current_w / 2, pygame.display.Info().current_h / 2))
    
    caselle = [[], [], [], [], [], [], [], [], [], []]
    for i in caselle:
        for j in range(10):
            i.append(" ")
    
    cella_surf_original = pygame.image.load("assets\\cell.png").convert_alpha()
    cella_surf = pygame.transform.scale_by(cella_surf_original, proporzioni_finestra / 1.8)
    
    while gioco:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                gioco = False
                pygame.quit()
                exit()
        
        if seleziona_livello:
            screen.blit(riquadro_surf, riquadro_rect)
            if riquadro_rect.collidepoint(pygame.mouse.get_pos()):
                if pygame.mouse.get_pressed()[0]:
                    seleziona_livello = False
                    screen.fill((0, 0, 0))
                    # fai in modo che venga selezionata la mappa
                    carica_mappa("mappe\\campagna_1.txt", info_mappa)
                    righe = info_mappa[1].split("|")
                    for val, riga in enumerate(caselle):
                        for i in range(len(riga)):
                            if righe[val][i] == "C":
                                riga[i] = (cella_surf.get_rect(midleft = (pygame.display.Info().current_w / 2 - cella_surf.get_width() * (i - 4), pygame.display.Info().current_h / 3 + cella_surf.get_height() * val)))
            
        else:
            for riga in caselle:
                for i in riga:
                    screen.blit(cella_surf, i)
            
        pygame.display.flip()
        clock.tick(60)