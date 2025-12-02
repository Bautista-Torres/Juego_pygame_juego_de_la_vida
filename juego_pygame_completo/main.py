import pygame
from funciones import *
from colores import * 

pygame.init()

pantalla = pygame.display.set_mode((1300, 700))

pygame.display.set_caption("juego de la vida")

boton_iniciar_juego = pygame.Rect(150, 200, 72, 50)
boton_puntajes = pygame.Rect(300, 200, 105, 50)
boton_volver = pygame.Rect(0, 0, 75, 42)
score = pygame.Rect(150, 10, 140, 50)
nombres = pygame.Rect(0, 80, 120, 45)
puntajes = pygame.Rect(300, 80, 120, 45)


font_input = pygame.font.SysFont("Arial", 30)

bandera_opcion = "menu"
sub_opcion_juego = "nombre"
scroll_y = 0
scroll_velocidad = 200

flag_correr = True
while flag_correr:
    lista_eventos = pygame.event.get()
    for evento in lista_eventos:
        if evento.type == pygame.QUIT:
            flag_correr = False
     
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if bandera_opcion == "menu":
                if boton_iniciar_juego.collidepoint(evento.pos):
                    bandera_opcion = "juego"
                    sub_opcion_juego = "nombre"
                if boton_puntajes.collidepoint(evento.pos):
                    bandera_opcion = "puntaje"
            
            else:
                if boton_volver.collidepoint(evento.pos):
                    bandera_opcion = "menu"
                    
    if bandera_opcion == "menu":
            
        menu(pantalla, boton_iniciar_juego, boton_puntajes, boton_volver, font_input)
        
    
    elif bandera_opcion == "juego":
        if sub_opcion_juego == "nombre":  
            
            accion = pedir_nombre(pantalla, font_input, boton_volver)
                
            if accion == "VOLVER":
                bandera_opcion = "menu"
            else:
                jugador = accion
                sub_opcion_juego = "tablero"
    
        elif sub_opcion_juego == "tablero":
            resultado = jugar(pantalla, font_input, boton_volver, jugador)
            
            if resultado == "menu":
                bandera_opcion = "menu"
    
    
    elif bandera_opcion == "puntaje":
        pantalla.fill(COLOR_BLANCO)
            
        mostrar_volver(pantalla, boton_volver, font_input)
            
        pygame.draw.rect(pantalla, BLACK, score)
        pantalla.blit(font_input.render("SCORE", True, COLOR_GRIS), (score.x+15, score.y+5))
        pygame.draw.rect(pantalla, RED2, nombres)
        pantalla.blit(font_input.render("Nombres", True, COLOR_GRIS), (nombres.x+5, nombres.y+5))
        pygame.draw.rect(pantalla, RED2, puntajes)
        pantalla.blit(font_input.render("Puntajes", True, COLOR_GRIS), (puntajes.x+5, puntajes.y+5))
            
        lista_nombres, lista_puntajes = mostrar_score_ascendente()
            
        y_inicio_filas = nombres.y + nombres.height + 5
        altura_disponible = pantalla.get_height() - y_inicio_filas - 50
        alto_fila = 30
        
        limite_scroll = len(lista_nombres) * alto_fila - altura_disponible
        if scroll_y > 0:
            scroll_y = 0
         
        dibujar_fila(nombres, puntajes, lista_nombres, lista_puntajes, font_input, pantalla, scroll_y)
           
        if evento.type == pygame.MOUSEWHEEL:
            scroll_y += evento.y * scroll_velocidad 
            
            if scroll_y > 0:
                scroll_y = 0
            
            if scroll_y < -limite_scroll:
                scroll_y = -limite_scroll
              
    pygame.display.flip()
    
pygame.quit()

