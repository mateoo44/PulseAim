import pygame
import random 
import math
import json
import array

pygame.init()

pulso_borde = 0
clicks_restantes = 50
aciertos_presicion = 0
boton_precision = pygame.Rect(300, 320, 200, 40)

ahora_rick = pygame.time.get_ticks()
boton_no_tocar = pygame.Rect(700, 20, 80, 30)
tiempo_rickroll = 0
rickroll_ultimo = 0
rickroll_indice = 0

sonidos_rick = []

try:
    rick_roll_audio = pygame.mixer.Sound("musica.ogg")
except pygame.error:
    rick_roll_audio = None
    
melodia_rick = []

    
puntos = 0

radio_inicial = 30

tiempo_total = 30
tiempo_inicio = pygame.time.get_ticks()

disparos_totales = 0
aciertos = 0
tiempo_reaccion = []
tiempo_aparicion = 0

fuente = pygame.font.SysFont("arial", 32)


ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pulseaim")
reloj = pygame.time.Clock()

objetivo_x = 400
objetivo_y = 300
objetivo_radio = 30



estado = "MENU"
fuente_titulo = pygame.font.SysFont("arial", 64)
tiempo_restante = 30

boton_facil = pygame.Rect(300, 210, 200, 50)
boton_normal = pygame.Rect(300, 275, 200, 50)
boton_dificil = pygame.Rect(300, 340, 200, 50)
boton_extremo = pygame.Rect(300, 405, 200, 50)
boton_modos = pygame.Rect(300, 480, 200, 48)
boton_volver = pygame.Rect(300, 500, 200, 44)
boton_traking = pygame.Rect(300, 250, 200, 44)


def generar_tono(frecuencia, duracion_ms, volumen):
    n_muestras = int(44100 * duracion_ms / 1000)
    muestras = []
    for i in range(n_muestras):
        valor = math.sin(2 * math.pi * frecuencia * i / 44100) * volumen * 32767
        muestras.append(int(valor))
    buffer = array.array('h', muestras).tobytes()
    
    return pygame.mixer.Sound(buffer=buffer)

    
racha = 0
multiplicador = 1    



dificultad = "NORMAL"

verde = (50, 200, 120)
celeste = (70, 160, 255)
naranja = (255, 128, 0)
rojo = (255, 70, 85)
blanco = (255, 255, 255)

pulso_x = 0
pulso_y = 0
pulso_radio = 0

vel_x = random.choice([-1, 1]) * 2
vel_y = random.choice([-1, 1]) * 2
vel_actual = 3
tiempo_dentro = 0
ultimo_punto = 0
tiempo_inicio_tracking = 0
ultimo_aumento_velocidad = 0

try:
    pygame.mixer.init(frequency=44100, size=-16, channels=1)
    sonido_activo = True
except pygame.error:
    sonido_activo = False
    print("audio no disponible")


try:
    with open("record.json", "r") as archivo:
        record = json.load(archivo)
except (FileNotFoundError, json.JSONDecodeError):
        record = {"FACIL": 0, "NORMAL":0, "DIFICIL":0, "EXTREMO":0, "TRACKING":0, "PRESICION":0}
        
if sonido_activo:
    sonido_acierto = generar_tono(880, 200, 0.3)
else:
    sonido_acierto = None
    
if sonido_activo:
    sonido_fallo = generar_tono(220, 120, 0.3)
else:
    sonido_fallo = None    
    
if sonido_activo:
    sonido_inicio1 = generar_tono(440, 600, 0.3)
    sonido_inicio2 = generar_tono(600, 400, 0.3)
    
if sonido_activo:
    sonido_gameover = generar_tono(250, 1000, 0.35)
else:
    sonido_gameover = None

sonidos_rick = []   
if sonido_activo:
    for freq, dur in melodia_rick:
        sonidos_rick.append(generar_tono(freq, dur, 0.35))
else:
    sonidos_rick = []
    
try:
    sonidos_rick = pygame.mixer.Sound("musica.ogg")
except pygame.error:
    sonidos_rick = None    

corriendo = True
while corriendo:
    
    if estado == "JUGANDO":
         
        
        

                
        
        
        segundos_pasados = (pygame.time.get_ticks() - tiempo_inicio) / 1000
        tiempo_restante = max(0, tiempo_total - segundos_pasados)
        
        if tiempo_restante == 0 and dificultad not in ("TRACKING", "PRESICION"):
            if sonido_activo:
                sonido_gameover.play()
            estado = "GAMEOVER"
            if puntos > record.get(dificultad, 0):
                record[dificultad] = puntos
                with open("record.json", "w") as archivo:
                    json.dump(record, archivo)
        
        if dificultad == "TRACKING":
            objetivo_x += vel_x
            objetivo_y += vel_y
            if objetivo_x - objetivo_radio <= 0:
                objetivo_x = objetivo_radio
                vel_x = -vel_x
            
            elif objetivo_x + objetivo_radio >= ANCHO:
                objetivo_x = ANCHO - objetivo_radio
                vel_x = -vel_x
            
            if objetivo_y - objetivo_radio <= 0:
              objetivo_y = objetivo_radio
              vel_y = -vel_y
            
            elif objetivo_y + objetivo_radio >= ALTO:
               objetivo_y = ALTO - objetivo_radio
               vel_y = -vel_y
               
            mouse_x, mouse_y = pygame.mouse.get_pos()
            distancia_mouse = math.hypot(mouse_x - objetivo_x, mouse_y - objetivo_y)
            
            if distancia_mouse <= objetivo_radio:
                tiempo_dentro += 1 / 60
                if tiempo_dentro - ultimo_punto >= 0.5:
                    puntos += 1
                    ultimo_punto = tiempo_dentro
                    if sonido_activo:
                        sonido_acierto.play()
        
            
            
            tiempo_tracking = (pygame.time.get_ticks() - tiempo_inicio_tracking) / 1000
            if tiempo_tracking - ultimo_aumento_velocidad  >= 7.0:
                vel_actual = min(vel_actual + 0.5, 12)
                vel_x = vel_actual if vel_x > 0 else -vel_actual
                vel_y = vel_actual if vel_y > 0 else -vel_actual
                ultimo_aumento_velocidad = tiempo_tracking
   
                
        
            
    if estado == "RICKROLL":
        ahora_rick = pygame.time.get_ticks()     
        if ahora_rick - tiempo_rickroll >= 8000:
            estado = "MENU" 
            if sonidos_rick:
                sonidos_rick.stop()  
            
                       
    for evento in pygame.event.get():
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                if estado == "GAMEOVER":
                   estado = "MENU"
                elif estado == "JUGANDO" and dificultad == "TRACKING":
                    if puntos > record.get("TRACKING", 0):
                       record["TRACKING"] = puntos
                       with open("record.json", "w") as archivo:
                            json.dump(record, archivo)
                    estado = "MENU_MODOS"
                
                elif dificultad == "PRECISION":
                    if aciertos_presicion > record.get("PRECISION", 0):
                        record["PRECISION"] = aciertos_presicion
                        with open("record.json", "w") as archivo:
                           json.dump(record, archivo)
                    estado = "MENU_MODOS"
                
                else:
                  if puntos > record.get(dificultad, 0):
                     record[dificultad] = puntos
                     with open("record.json", "w") as archivo:
                        json.dump(record, archivo)
                  estado = "MENU"        
                        
                
                        
        if evento.type == pygame.QUIT:  
            corriendo = False
        if evento.type == pygame.MOUSEBUTTONDOWN :
            if estado == "MENU":
                    

                
                if boton_facil.collidepoint(evento.pos):

                 
                    radio_inicial = 42
                    tiempo_total = 35
                    dificultad = "FACIL"
                    estado = "CUENTA"
                    cuentatiempo = pygame.time.get_ticks()
                
                elif boton_normal.collidepoint(evento.pos): 
                    radio_inicial = 30
                    tiempo_total = 30
                    dificultad = "NORMAL"
                    estado = "CUENTA"
                    cuentatiempo = pygame.time.get_ticks()
                elif boton_extremo.collidepoint(evento.pos):
                    radio_inicial = 18
                    tiempo_total = 20
                    dificultad = "EXTREMO"
                    estado = "CUENTA"
                    cuentatiempo = pygame.time.get_ticks()
                elif boton_dificil.collidepoint(evento.pos): 
                    radio_inicial = 22
                    tiempo_total = 25
                    dificultad = "DIFICIL"
                    estado = "CUENTA"
                    cuentatiempo = pygame.time.get_ticks() 
                elif boton_modos.collidepoint(evento.pos):
                    estado = "MENU_MODOS"  
                elif boton_no_tocar.collidepoint(evento.pos):
                    estado = "RICKROLL"
                    tiempo_rickroll = pygame.time.get_ticks()
                    rickroll_indice = 0
                    rickroll_ultimo = pygame.time.get_ticks()
                    if sonido_activo and sonidos_rick:
                        sonidos_rick.play()

                            
                
    
            elif estado == "MENU_MODOS":
                if boton_volver.collidepoint(evento.pos):
                    estado = "MENU"
                elif boton_traking.collidepoint(evento.pos):
                    dificultad = "TRACKING"
                    estado = "CUENTA"
                    cuentatiempo = pygame.time.get_ticks()
                elif boton_precision.collidepoint(evento.pos):
                    dificultad = "PRESICION"
                    tiempo_total = 99999999999999999999999999999999
                    estado = "CUENTA"
                    cuentatiempo = pygame.time.get_ticks()                    
            
                
                    
                    
            elif estado == "JUGANDO" and tiempo_restante > 0 and dificultad != "TRACKING":
                mouse_x, mouse_y = evento.pos
                distancia = math.hypot(mouse_x - objetivo_x, mouse_y -objetivo_y)
                disparos_totales += 1
                
                if distancia <= objetivo_radio:
                    pulso_x = objetivo_x
                    pulso_y = objetivo_y
                    pulso_radio = objetivo_radio
                    
                    aciertos += 1
                    ahora = pygame.time.get_ticks()
                    tiempo_reaccion.append(ahora - tiempo_aparicion)
                    tiempo_aparicion = ahora
                    if sonido_activo:
                        sonido_acierto.play()
                    
                    
                    objetivo_x = random.randint(objetivo_radio, ANCHO - objetivo_radio)
                    objetivo_y = random.randint(objetivo_radio, ALTO - objetivo_radio)
                    racha += 1
                    multiplicador = 1 + (racha // 5)
                    if multiplicador > 5:
                        multiplicador = 5
                        if racha % 5 == 0 and racha > 0:
                            if sonido_activo:
                                sonido_inicio2.play()
                    if dificultad == "PRESICION":
                        puntos += 1
                    else:    
                        puntos += multiplicador
                    
                    
                    if dificultad == "PRESICION":
                        aciertos_presicion += 1
                        if aciertos_presicion % 3 == 0:
                            objetivo_radio = max(15, objetivo_radio - 3)
                        clicks_restantes -= 1
                        if clicks_restantes <= 0:
                                estado = "GAMEOVER"
                                if aciertos_presicion  > record.get("PRESICION", 0):
                                    record ["PRESICION"] = aciertos_presicion
                                    with open("record.json", "w") as archivo:
                                        json.dump(record, archivo)
                    else:
                        if dificultad == "NORMAL":
                            objetivo_radio = max(12, objetivo_radio - 1)
                        elif dificultad in ("DIFICIL", "EXTREMO"):
                            objetivo_radio = max(10, objetivo_radio - 2)
                            
                            
                else:
                    racha = 0
                    multiplicador = 1
                    if dificultad == "PRESICION":
                        clicks_restantes -= 1
                        if clicks_restantes <= 0:
                            estado = "GAMEOVER"
                            if aciertos_presicion > record.get("PRESICION", 0):
                                record["PRESICION"] = aciertos_presicion
                                with open("record.json", "w") as archivo:
                                    json.dump(record, archivo)
                    elif dificultad == "EXTREMO":
                        puntos = max(0, puntos - 1)
                        if sonido_activo:
                            sonido_fallo.play()
                            
                  
    
    if estado == "CUENTA":
        falta = 3 - (pygame.time.get_ticks() - cuentatiempo) / 1000    
        numero  = math.ceil(falta)
            
        if numero <= 0:
            if sonido_activo:
                sonido_inicio1.play()
            pygame.time.set_timer(pygame.USEREVENT + 1, 80, loops=1)    
            
            estado = "JUGANDO"
            puntos = 0
            disparos_totales = 0
            aciertos = 0
            tiempo_reaccion = []
            tiempo_aparicion = pygame.time.get_ticks()
            tiempo_inicio = pygame.time.get_ticks()   
            racha = 0
            multiplicador = 1
             
            if dificultad == "PRESICION":
                objetivo_x = ANCHO // 2
                objetivo_y = ALTO // 2
                objetivo_radio = 35
                clicks_restantes = 50
                aciertos_presicion = 0
            else:
                objetivo_radio = radio_inicial
                
                
            if dificultad == "TRACKING":
               objetivo_x = ANCHO // 2
               objetivo_y = ALTO // 2
               objetivo_radio = 30
               vel_x = random.choice([-1, 1]) * vel_actual
               vel_y = random.choice([-1, 1]) * vel_actual
               vel_actual = 3
               tiempo_dentro = 0
               ultimo_punto = 0
               tiempo_inicio_tracking = pygame.time.get_ticks()
               ultimo_aumento_velocidad = 0
            else:
                objetivo_radio = radio_inicial
        

    
    
    pantalla.fill((18, 18, 28))
    for x in range(0, ANCHO, 40):
        pygame.draw.line(pantalla, (45, 45, 70,), (x, 0), (x, ALTO))
    for y in range(0, ALTO, 40):
        pygame.draw.line(pantalla, (45, 45, 70), (0, y), (ANCHO, y))   

    
    if estado == "MENU":
        #submenu
        mouse_pos = pygame.mouse.get_pos()
        if boton_modos.collidepoint(mouse_pos):
           pygame.draw.rect(pantalla, (160, 100, 220), boton_modos, border_radius=12)
           pygame.draw.rect(pantalla, blanco, boton_modos, 2, border_radius=12)
        
        else:
            pygame.draw.rect(pantalla, (160, 100, 220), boton_modos, border_radius=12)
                    

        texto_modos = fuente.render("MAS MODOS →", True, blanco)
        pantalla.blit(texto_modos, texto_modos.get_rect(center=boton_modos.center))
        
        mouse_pos = pygame.mouse.get_pos()

        if boton_normal.collidepoint(mouse_pos):
           pygame.draw.rect(pantalla, celeste, boton_normal, border_radius=12)
           pygame.draw.rect(pantalla, blanco, boton_normal , 2, border_radius=12)
        
        else:
            pygame.draw.rect(pantalla, celeste, boton_normal, border_radius=12)
                    

            

        texto_normal = fuente.render("NORMAL", True, blanco)
        pantalla.blit(texto_normal, texto_normal.get_rect(center=boton_normal.center))
        rec_n = fuente.render(f"record: {record.get('NORMAL', 0)}", True, (255, 215, 0))
        rec_n_ubi = rec_n.get_rect(midleft=(500, boton_normal.centery))
        pantalla.blit(rec_n, rec_n_ubi)
        
        if boton_dificil.collidepoint(mouse_pos):
           pygame.draw.rect(pantalla, naranja, boton_dificil, border_radius=12)
           pygame.draw.rect(pantalla, blanco, boton_dificil, 2, border_radius=12)
        
        else:
            pygame.draw.rect(pantalla, naranja, boton_dificil, border_radius=12)
                    
        

        texto_dificil = fuente.render("DIFICIL", True, blanco)
        pantalla.blit(texto_dificil, texto_dificil.get_rect(center=boton_dificil.center))
        rec_d = fuente.render(f"record: {record.get('DIFICIL', 0)}", True, (255, 215, 0))
        rec_d_ubi = rec_d.get_rect(midleft=(500, boton_dificil.centery))
        pantalla.blit(rec_d, rec_d_ubi)
        
        if boton_extremo.collidepoint(mouse_pos):
           pygame.draw.rect(pantalla, rojo, boton_extremo, border_radius=12)
           pygame.draw.rect(pantalla, blanco, boton_extremo, 2, border_radius=12)
        
        else:
            pygame.draw.rect(pantalla, rojo, boton_extremo, border_radius=12)
            
        texto_extremo = fuente.render("EXTREMO", True, blanco)
        pantalla.blit(texto_extremo, texto_extremo.get_rect(center=boton_extremo.center))
        rec_e = fuente.render(f"record: {record.get('EXTREMO', 0)}", True, (255, 215, 0))
        rec_e_ubi = rec_e.get_rect(midleft=(500, boton_extremo.centery))
        pantalla.blit(rec_e, rec_e_ubi)
        
        if boton_facil.collidepoint(mouse_pos):
           pygame.draw.rect(pantalla, verde, boton_facil, border_radius=12)
           pygame.draw.rect(pantalla, blanco, boton_facil, 2, border_radius=12)
        
        else:
            pygame.draw.rect(pantalla, verde, boton_facil, border_radius=12)
            
        texto_facil = fuente.render("FACIL", True, blanco)
        pantalla.blit(texto_facil, texto_facil.get_rect(center=boton_facil.center))
        rec_f = fuente.render(f"record: {record.get('FACIL', 0)}", True, (255, 215, 0))
        rec_f_ubi =  rec_f.get_rect(midleft=(500, boton_facil.centery))
        pantalla.blit(rec_f, rec_f_ubi)        
        
        t  = pygame.time.get_ticks() / 500
        brillo = int(200 + 55 * math.sin(t))
        color_titulo = (brillo, brillo, brillo)
        texto_titulo = fuente_titulo.render("PULSEAIM", True, color_titulo)
        pantalla.blit(texto_titulo, texto_titulo.get_rect(center=(ANCHO//2, 80)))
        
        sub_brillo = int(150 + 45 * math.sin(t))
        color_subtitulo = (sub_brillo, sub_brillo, sub_brillo)
        subtitulo = fuente.render("Aim Trainer", True, color_subtitulo)
        pantalla.blit(subtitulo, subtitulo.get_rect(center=(ANCHO//2, 120)))

        pygame.draw.rect(pantalla, (80, 80, 100), boton_no_tocar, border_radius=8)
        fuente_chica = pygame.font.SysFont("Arial", 14)
        texto_nt = fuente_chica.render("NO TOCAR", True, blanco)
        pantalla.blit(texto_nt, texto_nt.get_rect(center=boton_no_tocar.center))
        
        
    elif estado == "CUENTA":
        texto_cuenta = fuente_titulo.render(str(numero), True, (255, 255, 255))
        pantalla.blit(texto_cuenta, (380, 250))
        texto_record = fuente.render(f"Record:{record.get(dificultad, 0)}", True, (255, 215, 0))
        
    elif estado == "RICKROLL":
        t = pygame.time.get_ticks()
        color_fondo = ((t // 80) % 255,(t // 120) % 255, (t // 160) % 255)
        pantalla.fill(color_fondo)
        
        titulo_rick = fuente_titulo.render("NUNCA DIGAS....", True, blanco)
        pantalla.blit(titulo_rick, titulo_rick.get_rect(center= (ANCHO // 2, 220)))
        
        sub_rick = fuente.render("SABIAS QUE NO TENIAS QUE TOCAR", True, blanco)
        pantalla.blit(sub_rick, sub_rick.get_rect(center=(ANCHO // 2, 300)))
        
    elif estado == "GAMEOVER":
        
        
        tarjeta = pygame.Rect(180, 100, 440, 400)
        
        
        presicion = (aciertos / disparos_totales * 100) if disparos_totales > 0 else 0
        reaccion_prom = (sum(tiempo_reaccion) / len(tiempo_reaccion)) if tiempo_reaccion else 0
        
        
        pygame.draw.rect(pantalla, (30, 32, 48), tarjeta, border_radius=16)
        pygame.draw.rect(pantalla, (100, 220, 255), tarjeta, 2, border_radius=16)
        
        tiempoa = fuente_titulo.render(f"¡TIEMPO!", True, (255, 255, 255))
        pantalla.blit(tiempoa, tiempoa.get_rect(center=(400, 140)))
               
        gameover = fuente_titulo.render(f"Puntaje: {puntos}", True, (255, 255, 255))
        pantalla.blit(gameover, gameover.get_rect(center=(400, 210)))
        
        if dificultad == "PRESICION":
            texto_stats = fuente.render(f"Acierto: {aciertos_presicion}/50", True, (255, 255, 255))
            pantalla.blit(texto_stats, texto_stats.get_rect(center=(400, 270))) 
            texto_extra = fuente.render(f"presicion: {presicion:.1f}%", True, blanco)
            pantalla.blit(texto_extra, texto_extra.get_rect(center=(400, 310)))
            
        else:
            texto_stats = fuente.render(f"presicion: {presicion:.1f}%", True, blanco)
            pantalla.blit(texto_stats, texto_stats.get_rect(center=(400, 270)))
            
            texto_reaccion = fuente.render(f"reaccion: {int(reaccion_prom)} ms", True, blanco)
            pantalla.blit(texto_reaccion, texto_reaccion.get_rect(center=(400, 310))) 
       
        


            
        espacio = fuente.render("toca ESPACIO para volver...", True, (255, 255, 255))
        pantalla.blit(espacio, espacio.get_rect(center=(400, 450)))
    
    elif estado == "JUGANDO":
        for x in range(0, ANCHO, 40):
            pygame.draw.line(pantalla, (25, 25, 40,), (x, 0), (x, ALTO))
        for y in range(0, ALTO, 40):
            pygame.draw.line(pantalla, (23, 23, 40), (x, 0), (ANCHO, y))        

        if racha >= 5:
            if multiplicador == 2:
                color_borde = verde
                grosor = 4
            elif multiplicador == 3:
                color_borde = (255, 215, 0)
                grosor = 6
            elif multiplicador == 4:
                color_borde = naranja
                grosor = 8
            else:
                color_borde = rojo
                grosor = 10
                
            if multiplicador >= 5:
                pulso_borde = int(3 * math.sin(pygame.time.get_ticks() / 150))
                grosor += pulso_borde
            
            
            pygame.draw.rect(pantalla, color_borde, (0, 0, ANCHO, grosor))
            pygame.draw.rect(pantalla, color_borde, (0, ALTO - grosor, ANCHO, grosor)) 
            pygame.draw.rect(pantalla, color_borde, (0, 0, grosor, ALTO))
            pygame.draw.rect(pantalla, color_borde, (ANCHO - grosor, 0, grosor, ALTO))  
            
            
            texto_racha = fuente.render(f"RACHA x{multiplicador}", True, color_borde)
            pantalla.blit(texto_racha, (20, 60))
           
        if pulso_radio > 0:
            pygame.draw.circle(pantalla, (100, 220, 255), (pulso_x, pulso_y), pulso_radio, 3)
            pulso_radio += 4
            if pulso_radio > 80:
                pulso_radio = 0
                
        if dificultad == "PRESICION":
            texto_ui = fuente.render(f"clicks: {clicks_restantes}", True, (255, 255, 255))
            pantalla.blit(texto_ui, (600, 20))
        
        elif dificultad != "TRACKING":
                tiempo = fuente.render(f"tiempo: {tiempo_restante:.1f}", True, (255, 255, 255))
                pantalla.blit(tiempo, (600, 20))
                
        if dificultad == "TRACKING": 
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if math.hypot(mouse_x - objetivo_x, mouse_y - objetivo_y)  <=  objetivo_radio:
                pygame.draw.circle(pantalla, verde, (int(objetivo_x), int(objetivo_y)), objetivo_radio + 6, 3)
                
            
        pygame.draw.circle((pantalla), (255, 70, 85), (objetivo_x, objetivo_y), (objetivo_radio))
        pygame.draw.circle((pantalla), (255, 255, 255), (objetivo_x, objetivo_y), int(objetivo_radio * 0.65))
        pygame.draw.circle((pantalla), (255, 70, 85), (objetivo_x, objetivo_y), int(objetivo_radio * 0.3))

            
        texto_puntos = fuente.render((f"puntos: {puntos}"), True, (255, 255, 255))
        pantalla.blit(texto_puntos, (20, 20))
        
        texto_salir = fuente_chica.render("toca ESPACIO para salir", True, (150, 150, 170))
        pantalla.blit(texto_salir, texto_salir.get_rect(center=(ANCHO // 2, ALTO - 25)))          
        
    elif estado == "MENU_MODOS":
        
        t  = pygame.time.get_ticks() / 500
        brillo = int(200 + 55 * math.sin(t))
        color_menumodos = (brillo, brillo, brillo)        
        
        texto_sub = fuente_titulo.render("MENU MODOS", True, color_menumodos)
        pantalla.blit(texto_sub, texto_sub.get_rect(center=(ANCHO // 2, 100)))
        
        mouse_pos = pygame.mouse.get_pos()
        if boton_traking.collidepoint(mouse_pos):
           pygame.draw.rect(pantalla, celeste, boton_traking, border_radius=12)
           pygame.draw.rect(pantalla, blanco, boton_traking, 2, border_radius=12)
        
        else:
            pygame.draw.rect(pantalla, celeste, boton_traking, border_radius=12)        
        
        texto_tracking = fuente.render("TRACKING", True, blanco)
        pantalla.blit(texto_tracking, texto_tracking.get_rect(center=boton_traking.center))
        rec_track = fuente.render(f"record: {record.get('TRACKING', 0)}", True, (255, 215, 0))
        pantalla.blit(rec_track, rec_track.get_rect(midleft=(500, boton_traking.centery)))

        
        if boton_volver.collidepoint(mouse_pos):
           pygame.draw.rect(pantalla, (80, 80, 100), boton_volver, border_radius=12)
           pygame.draw.rect(pantalla, blanco, boton_volver, 2, border_radius=12)
        
        else:
            pygame.draw.rect(pantalla, (80, 80, 100), boton_volver, border_radius=12)        
        

        texto_volver = fuente.render("← VOLVER", True, blanco)
        pantalla.blit(texto_volver, texto_volver.get_rect(center=boton_volver.center))

        if boton_precision.collidepoint(mouse_pos):
           pygame.draw.rect(pantalla, naranja, boton_precision, border_radius=12)
           pygame.draw.rect(pantalla, blanco, boton_precision, 2, border_radius=12)
        
        else:
            pygame.draw.rect(pantalla, naranja, boton_precision, border_radius=12)        
        
        
        texto_presicion = fuente.render("PRESICION", True, blanco)
        pantalla.blit(texto_presicion, texto_presicion.get_rect(center=boton_precision.center))
        rec_prec = fuente.render(f"record: {record.get('PRESICION', 0)}", True, (255, 215, 0))
        pantalla.blit(rec_prec, rec_prec.get_rect(midleft=(500, boton_precision.centery)))
        
                
    
    pygame.display.flip()
    reloj.tick(60)
    
pygame.quit