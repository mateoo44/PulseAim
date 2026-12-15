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

mejor_puntaje = 0

estado = "MENU"
boton_jugar = pygame.Rect(300, 260, 200, 60)
fuente_titulo = pygame.font.SysFont("arial", 64)
tiempo_restante = 30

corriendo = True
while corriendo:
    
    if estado == "JUGANDO":
        segundos_pasados = (pygame.time.get_ticks() - tiempo_inicio) / 1000
        tiempo_restante = max(0, tiempo_total - segundos_pasados)
        if tiempo_restante == 0:
            estado = "GAMEOVER"
    for evento in pygame.event.get():
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE and estado == "GAMEOVER":
                estado = "MENU"
        if evento.type == pygame.QUIT:  
            corriendo = False
        if evento.type == pygame.MOUSEBUTTONDOWN :
            if estado == "MENU":
                if boton_jugar.collidepoint(evento.pos):
                    estado = "CUENTA"
                    cuentatiempo = pygame.time.get_ticks()
                    
            elif estado == "JUGANDO" and tiempo_restante > 0 :
                mouse_x, mouse_y = evento.pos
                distancia = math.hypot(mouse_x - objetivo_x, mouse_y -objetivo_y)
                
                if distancia <= objetivo_radio:
                    objetivo_x = random.randint(objetivo_radio, ANCHO - objetivo_radio)
                    objetivo_y = random.randint(objetivo_radio, ALTO - objetivo_radio)
                    puntos += 1
    if estado == "CUENTA":
        falta = 3 - (pygame.time.get_ticks() - cuentatiempo) / 1000    
        numero  = math.ceil(falta)
        if numero <= 0:
            estado = "JUGANDO"
            puntos = 0
            tiempo_inicio = pygame.time.get_ticks()            
            
        

    
    
    pantalla.fill((18, 18, 28))
    if estado == "MENU":
        mejor_puntaje_dibujo = fuente.render(f"Record: {mejor_puntaje}", True, (255, 255, 255))
        texto_titulo = fuente_titulo.render("PULSEAIM", True, (255, 255, 255))
        pantalla.blit(texto_titulo, (260, 190))
        pygame.draw.rect(pantalla, (50, 200, 120), boton_jugar, border_radius=12)
        texto_jugar = fuente.render("JUGAR", True, (255, 255, 255))
        pantalla.blit(texto_jugar, (345, 272))
        pantalla.blit(mejor_puntaje_dibujo, (345, 400))
        
    elif estado == "CUENTA":
        texto_cuenta = fuente_titulo.render(str(numero), True, (255, 255, 255))
        pantalla.blit(texto_cuenta, (380, 250))
    elif estado == "GAMEOVER":
        if puntos > mejor_puntaje:
            mejor_puntaje = puntos
            mejoraste = fuente_titulo.render(f"tu nuevo record es: {mejor_puntaje}.¡¡Felicitaciones!!", True, (255, 255, 255))
            pantalla.blit(mejoraste, (200, 140))
        else:
            gameover = fuente_titulo.render(f"puntaje final de : {puntos}", True, (255, 255, 255))
            pantalla.blit(gameover, (200, 140))
            
        espacio = fuente.render("toca ESPACIO para volver al menu", True, (255, 255, 255))
        pantalla.blit(espacio, (200, 320))
    
    elif estado == "JUGANDO":
        pygame.draw.circle((pantalla), (255, 80, 80), (objetivo_x, objetivo_y), (objetivo_radio))
        texto_puntos = fuente.render((f"puntos: {puntos}"), True, (255, 255, 255))
        tiempo = fuente.render((f"tiempo: {tiempo_restante:.1f}"), True, (255, 255, 255))            
        pantalla.blit(texto_puntos, (20, 20))
        pantalla.blit(tiempo, (600, 20))
                
    
    pygame.display.flip()
    reloj.tick(60)
    
pygame.quit