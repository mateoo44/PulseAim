import pygame
import random 
import math

pygame.init()



ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pulseaim")
reloj = pygame.time.Clock()

objetivo_x = 400
objetivo_y = 300
objetivo_radio = 30




corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:  
            corriendo = False
        if evento.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = evento.pos
            distancia = math.hypot(mouse_x - objetivo_x, mouse_y -objetivo_y)    
            if distancia <= objetivo_radio:
                objetivo_x = random.randint(objetivo_radio, ANCHO - objetivo_radio)
                objetivo_y = random.randint(objetivo_radio, ALTO - objetivo_radio)
        

    
    
    pantalla.fill((18, 18, 28))
    pygame.draw.circle((pantalla), (255, 80, 80), (objetivo_x, objetivo_y), (objetivo_radio))
    pygame.display.flip()
    reloj.tick(60)
    
pygame.quit