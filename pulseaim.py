import pygame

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
            
    
    
    pantalla.fill((18, 18, 28))
    pygame.draw.circle((pantalla), (255, 80, 80), (objetivo_x, objetivo_y), (objetivo_radio))
    pygame.display.flip()
    reloj.tick(60)
    
pygame.quit