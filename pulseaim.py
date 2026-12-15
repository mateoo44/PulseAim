import pygame
import random 
import math

pygame.init()

puntos = 0

tiempo_total = 30
tiempo_inicio = pygame.time.get_ticks()


fuente = pygame.font.SysFont("arial", 32)


ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pulseaim")
reloj = pygame.time.Clock()

objetivo_x = 400
objetivo_y = 300
objetivo_radio = 30

estado = "MENU"
boton_jugar = pygame.Rect(300, 260, 200, 60)
fuente_titulo = pygame.font.SysFont("arial", 64)


corriendo = True
while corriendo:
    segundos_pasados = (pygame.time.get_ticks() - tiempo_inicio) / 1000
    tiempo_restante = max(0, tiempo_total - segundos_pasados)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:  
            corriendo = False
        if evento.type == pygame.MOUSEBUTTONDOWN and tiempo_restante > 0:
            if estado == "MENU":
                if boton_jugar.collidepoint(evento.pos):
                    estado = "JUGANDO"
                    puntos = 0 
                    tiempo_inicio = pygame.time.get_ticks()
                    
                
            elif estado == "JUGANDO" and tiempo_restante > 0:
                mouse_x, mouse_y = evento.pos
                distancia = math.hypot(mouse_x - objetivo_x, mouse_y -objetivo_y)
                
                if distancia <= objetivo_radio:
                    objetivo_x = random.randint(objetivo_radio, ANCHO - objetivo_radio)
                    objetivo_y = random.randint(objetivo_radio, ALTO - objetivo_radio)
                    puntos += 1
                
            
        

    
    
    pantalla.fill((18, 18, 28))
    if estado == "MENU":
        texto_titulo = fuente_titulo.render("PULSEAIM", True, (255, 255, 255))
        pantalla.blit(texto_titulo, (260, 190))
        pygame.draw.rect(pantalla, (50, 200, 120), boton_jugar, border_radius=12)
        texto_jugar = fuente.render("JUGAR", True, (255, 255, 255))
        pantalla.blit(texto_jugar, (345, 272))
    
    elif estado == "JUGANDO":
        pygame.draw.circle((pantalla), (255, 80, 80), (objetivo_x, objetivo_y), (objetivo_radio))
        texto_puntos = fuente.render((f"puntos: {puntos}"), True, (255, 255, 255))
        tiempo = fuente.render((f"tiempo: {tiempo_restante:.1f}"), True, (255, 255, 255))            
        pantalla.blit(texto_puntos, (20, 20))
        pantalla.blit(tiempo, (600, 20))
                
    
    pygame.display.flip()
    reloj.tick(60)
    
pygame.quit