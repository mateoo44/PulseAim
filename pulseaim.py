import pygame
import random 
import math
import json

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

pulso_x = 0
pulso_y = 0
pulso_radio = 0

try:
    with open("record.json", "r") as archivo:
        datos = json.load(archivo)
        mejor_puntaje = datos.get("record", 0)
except FileNotFoundError:
    mejor_puntaje = 0
        
   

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
                    pulso_x = objetivo_x
                    pulso_y = objetivo_y
                    pulso_radio = objetivo_radio
                    
                    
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
        tarjeta = pygame.Rect(200, 120, 400, 360)
        
        pygame.draw.rect(pantalla, (30, 32, 48), tarjeta, border_radius=16)
        pygame.draw.rect(pantalla, (100, 220, 255), tarjeta, 2, border_radius=16)
        if puntos > mejor_puntaje:
            mejor_puntaje = puntos
            with open ("record.json", "w") as archivo:
                json.dump({"record" : mejor_puntaje}, archivo)
        
        tiempoa = fuente_titulo.render(f"¡TIEMPO!", True, (255, 255, 255))
        pantalla.blit(tiempoa, tiempoa.get_rect(center=(400, 150)))
               
        gameover = fuente_titulo.render(f"Puntaje: {puntos}", True, (255, 255, 255))
        pantalla.blit(gameover, gameover.get_rect(center=(400, 250)))
        record = fuente.render(f"Record: {mejor_puntaje}", True, (255, 215, 0))
        pantalla.blit(record, record.get_rect(center=(400, 300)))
            
        espacio = fuente.render("toca ESPACIO para volver...", True, (255, 255, 255))
        pantalla.blit(espacio, espacio.get_rect(center=(400, 400)))
    
    elif estado == "JUGANDO":
        if pulso_radio > 0:
            pygame.draw.circle(pantalla, (100, 220, 255), (pulso_x, pulso_y), pulso_radio, 3)
            pulso_radio += 4
            if pulso_radio > 80:
                pulso_radio = 0
        pygame.draw.circle((pantalla), (255, 70, 85), (objetivo_x, objetivo_y), (objetivo_radio))
        pygame.draw.circle((pantalla), (255, 255, 255), (objetivo_x, objetivo_y), int(objetivo_radio * 0.65))
        pygame.draw.circle((pantalla), (255, 70, 85), (objetivo_x, objetivo_y), int(objetivo_radio * 0.3))
        texto_puntos = fuente.render((f"puntos: {puntos}"), True, (255, 255, 255))
        tiempo = fuente.render((f"tiempo: {tiempo_restante:.1f}"), True, (255, 255, 255))            
        pantalla.blit(texto_puntos, (20, 20))
        pantalla.blit(tiempo, (600, 20))
                
    
    pygame.display.flip()
    reloj.tick(60)
    
pygame.quit