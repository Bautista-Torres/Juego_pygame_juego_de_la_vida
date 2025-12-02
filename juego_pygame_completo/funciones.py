import pygame
import random
from preguntas import *
from colores import *
from copy import deepcopy


def menu(pantalla, boton_iniciar_juego, boton_puntajes, boton_volver, font_input):
    pantalla.fill(COLOR_CELESTE)
        
    pygame.draw.rect(pantalla, RED1, boton_iniciar_juego)
    pygame.draw.rect(pantalla, GREEN, boton_puntajes)
    pygame.draw.rect(pantalla, COLOR_AMARILLO, boton_volver)
        
    font_jugar_surface = font_input.render("jugar", True, COLOR_GRIS)
    pantalla.blit(font_jugar_surface, (boton_iniciar_juego.x+5 , boton_iniciar_juego.y + 5))
        
    font_puntajes_surface = font_input.render("puntajes", True, COLOR_GRIS)
    pantalla.blit(font_puntajes_surface, (boton_puntajes.x+5 , boton_puntajes.y + 5))
            
    font_volver_surface = font_input.render("volver", True, COLOR_GRIS)
    pantalla.blit(font_volver_surface, (boton_volver.x+5, boton_volver.y+5))
 

    
def pedir_nombre(pantalla, font_input, boton_volver):
    
    nombre = ""
    escribiendo = True
    nombre_rect = pygame.Rect(100, 150, 300, 40)
    
    while escribiendo:
        pantalla.fill(GREEN)
        mostrar_volver(pantalla, boton_volver, font_input)
        
        ingreso_nombre = font_input.render("Ingrese nombre", True, COLOR_GRIS)
        pantalla.blit(ingreso_nombre, (100, 100))
        
        pygame.draw.rect(pantalla, COLOR_CELESTE, nombre_rect)
        render_nombre = font_input.render(nombre, True, BLACK)
        pantalla.blit(render_nombre, (nombre_rect.x+5, nombre_rect.y+5))
        
        pygame.display.flip()

        for evento in pygame.event.get():
            
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if click_boton_volver(evento, boton_volver):
                    escribiendo = False
                    return "VOLVER"
                    
            elif evento.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    if validar_nombre(nombre):
                        escribiendo = False
                elif evento.key == pygame.K_BACKSPACE:
                    nombre = nombre[:-1]
                else:
                    nombre += evento.unicode
                    
    return nombre

def click_boton_volver(evento, boton_volver):
    resultado = False
    if evento.type == pygame.MOUSEBUTTONDOWN:
        if boton_volver.collidepoint(evento.pos):
            resultado = True
    return resultado

def jugar(pantalla, font_input, boton_volver, nombre):
    
    tablero = [0, 1, -1, 0, 1, -1, 0, 1, -1, 0, 1, 0, 1, 0, 1]           
    puntaje_inicial = 15000
    posicion = 0 
    preguntas_disponibles = deepcopy(preguntas)

    boton_dado = pygame.Rect(0, 330, 150, 50)
    dado_rect = pygame.Rect(180, 330, 60, 50)
    
    numero_dado = -1
    juego_terminado = False
    
    corriendo = True
    while corriendo:
        
        pantalla.fill(COLOR_BLANCO)
        
        pantalla.blit(font_input.render("Jugador: "+ nombre, True, BLACK), (50, 10))
        tablero_grafico(pantalla, tablero, posicion)
        pantalla.blit(font_input.render("Puntaje: "+ str(puntaje_inicial), True, BLACK), (50,220))
        
        
        texto_dado = font_input.render("Dado", True, BLACK)
        
        pygame.draw.rect(pantalla, GREEN1, boton_dado)
        pantalla.blit(texto_dado, texto_dado.get_rect(center=boton_dado.center))
        
        pygame.draw.rect(pantalla, BLACK, dado_rect, 3)
        
        if numero_dado != -1:
            numero_surface = font_input.render(str(numero_dado), True, BLACK)
            pantalla.blit(numero_surface, numero_surface.get_rect(center=dado_rect.center))
        
        pygame.display.flip()
        
        for evento in pygame.event.get():
            
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if boton_dado.collidepoint(evento.pos):
                    
                    numero_dado = random.randint(1,6)
                    posicion = mover_jugador(posicion, numero_dado, tablero)
                    puntaje_inicial = posicion_puntaje_tablero(tablero, posicion, puntaje_inicial, preguntas_disponibles, pantalla, font_input)
                    
                    if posicion == len(tablero) - 1 or puntaje_inicial <=0:
                        guardar_score(nombre, puntaje_inicial)
                        juego_terminado = True
                        
                    
                    if juego_terminado:
                        return pantalla_ganador(pantalla, font_input, nombre, puntaje_inicial)

    
def tablero_grafico(pantalla, tablero, posicion_jugador):
    
    font_tablero = pygame.font.SysFont("Arial", 25)
    
    for i in range(len(tablero)):
        if tablero[i] == 0:
            color = YELLOW1
        elif tablero[i] == 1:
            color = BLUE2
        elif tablero[i] == -1:
            color = RED1
            
        fila = i // 5
        columna = i % 5
        
        x = 50 + columna * (50 + 5)
        y = 50 + fila * (50 + 5)
        
        pygame.draw.rect(pantalla, color, (x, y, 50 , 50))
        pygame.draw.rect(pantalla, BLACK, (x, y, 50, 50),2)
        
        numero_font_tablero = font_tablero.render(str(tablero[i]), True, BLACK)
        numero_rect = numero_font_tablero.get_rect(center=(x + 25, y + 25))
        pantalla.blit(numero_font_tablero, numero_rect)
        
        if i == posicion_jugador:
            pygame.draw.circle(pantalla, BLACK, (x+5, y+40),6)
        
   
                   

def pantalla_ganador(pantalla, font_input, nombre, puntaje):
    
    corriendo = True
    
    while corriendo:
        pantalla.fill(COLOR_CELESTE)
        
        texto1 = font_input.render("¡Felicidades " + nombre + "!", True, BLACK)
        texto2 = font_input.render("¡Llegaste al final!", True, BLACK)
        texto3 = font_input.render("Puntaje final: " + str(puntaje), True, BLACK)
        texto4 = font_input.render("Hacé click para volver al menú", True, BLACK)

        pantalla.blit(texto1, (100, 150))
        pantalla.blit(texto2, (100, 200))
        pantalla.blit(texto3, (100, 250))
        pantalla.blit(texto4, (50, 350))
        
        pygame.display.flip()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.MOUSEBUTTONDOWN:
                return "menu"
                              
    
                       
               
def validar_nombre(nombre:str) -> bool:
    es_valido = True
    
    for letra in nombre: 
        letra = ord(letra)
        if (letra < 65 or letra > 90) and (letra < 97 or letra > 122):
            es_valido = False
    return es_valido




def mover_jugador(posicion:int, dado:int, tablero:list) -> int:
    posicion += dado
    
    if posicion >= len(tablero) - 1:
        posicion = len(tablero) - 1  
        
    return posicion



def suma_resta_puntaje(puntaje_inicial:int, cantidad:int, operacion:str) -> int:
    if (operacion == "sumar" or operacion == "restar"):
        resultado = puntaje_inicial + cantidad
        return resultado
    


def posicion_puntaje_tablero(tablero:list, posicion:int, puntaje_inicial:int, preguntas_disponibles:list, pantalla, font_input) -> int:
    
    casillero = tablero[posicion]

    if casillero == 1:
        print("Sumaste 3000 puntos")
        puntaje_inicial = suma_resta_puntaje(puntaje_inicial, 3000, "sumar")

    elif casillero == -1:
        print("Restaste 3000 puntos")
        puntaje_inicial = suma_resta_puntaje(puntaje_inicial, -3000, "restar")

    elif casillero == 0:
            if len(preguntas_disponibles) == 0:
                print("No quedan más preguntas de trivia.")
            else:
                print("TRIVIA")
                pregunta = pregunta_al_azar(preguntas_disponibles)
                respuesta = mostrar_trivia(pantalla, font_input, pregunta)
                puntaje_inicial = verificar_respuesta(pregunta, respuesta, puntaje_inicial, pantalla, font_input)

    return puntaje_inicial

    
def pregunta_al_azar(preguntas_disponibles:list):
    
    pregunta = random.choice(preguntas_disponibles)
    preguntas_disponibles.remove(pregunta) 
    
    print(pregunta["pregunta"])
    print("a)", pregunta["respuesta_a"])
    print("b)", pregunta["respuesta_b"])
    print("c)", pregunta["respuesta_c"])
    
    return pregunta
   
def mostrar_trivia(pantalla, font_input, pregunta):
    opcion_a = pygame.Rect(50, 250, 350, 50)
    opcion_b = pygame.Rect(50, 320, 350, 50)
    opcion_c = pygame.Rect(50, 390, 350, 50)
    
    rectangulos = [opcion_a, opcion_b, opcion_c]
    letras = ["a", "b", "c"]
    
    corriendo = True
    
    while corriendo:
        pantalla.fill(COLOR_BLANCO)
        
        texto_pregunta = font_input.render(pregunta["pregunta"], True, BLACK)
        pantalla.blit(texto_pregunta, (0, 100))
        
        for i in range(3):
            rect = rectangulos[i]
            letra = letras[i]
            
            pygame.draw.rect(pantalla, BLUE, rect)
            
            texto = font_input.render(letra + ")" + pregunta["respuesta_" + letra], True, BLACK)
            pantalla.blit(texto, (rect.x + 10, rect.y +10))
        
        pygame.display.flip()
        
        for evento in pygame.event.get():
            
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            if evento.type == pygame.MOUSEBUTTONDOWN: #consejo / usar collidelist
                for i in range(3):
                    if rectangulos[i].collidepoint(evento.pos):
                        return letras[i]   

def verificar_respuesta(pregunta, respuesta, puntaje, pantalla, font_input) -> int:
    
    pantalla.fill(COLOR_BLANCO)
    
    if respuesta == pregunta["respuesta_correcta"]:
        mensaje = "Respuesta correcta! Sumas 3000 puntos"
        puntaje = suma_resta_puntaje(puntaje, 3000, "sumar")
        
    else:
        mensaje = "Respuesta Incorrecta! Restas 3000 puntos"
        puntaje = suma_resta_puntaje(puntaje, -3000, "restar")
        
        correcta = pregunta["respuesta_correcta"]
        texto_respuesta_correcta = font_input.render("La respuesta correcta era: " + correcta, True, BLACK)
        pantalla.blit(texto_respuesta_correcta, (80, 280))
        
    texto_mensaje = font_input.render(mensaje, True, COLOR_GRIS)
    pantalla.blit(texto_mensaje, (50,250))
    
    pygame.display.flip()
    pygame.time.delay(2000)
    
    return puntaje
   
 
def guardar_score(nombre, puntaje):
    with open("score.csv", "a") as archivo:
        archivo.write(nombre +"="+ str(puntaje) + "\n")
         
              
        
def mostrar_score_ascendente()-> list: 
    
    lista_nombres = []
    lista_puntajes = []
    
    with open("score.csv", "r") as archivo:
        for codigo in archivo:
            nombre_puntaje = codigo.split("=")
            
            nombre = nombre_puntaje[0]
            puntaje = int(nombre_puntaje[1])
    
            lista_nombres.append(nombre)
            lista_puntajes.append(puntaje)
            
    ordenamiento_ascendente(lista_nombres, lista_puntajes)
    
    return lista_nombres, lista_puntajes



def ordenamiento_ascendente(lista_nombres:list, lista_puntajes:list):
    for i in range(len(lista_puntajes)-1):
        for j in range(i+1, len(lista_puntajes)):
            if lista_puntajes[i] > lista_puntajes[j]:
                
                aux_puntajes = lista_puntajes[i]
                lista_puntajes[i] = lista_puntajes[j]
                lista_puntajes[j] = aux_puntajes
                
                aux_nombres = lista_nombres[i]
                lista_nombres[i] = lista_nombres[j]
                lista_nombres[j] = aux_nombres
                

def dibujar_fila(nombre, puntajes, lista_nombres, lista_puntajes, font_input, pantalla, scroll_y):
    
    y = nombre.y + 40 + scroll_y
    
    for i in range(len(lista_nombres)):
        fila_nombre = font_input.render(lista_nombres[i], True, COLOR_GRIS)
        pantalla.blit(fila_nombre, (nombre.x+5, y))
        
        fila_puntaje = font_input.render(str(lista_puntajes[i]), True, COLOR_GRIS)
        pantalla.blit(fila_puntaje, (puntajes.x+5, y))
        
        pygame.draw.line(pantalla, BLACK, (nombre.x, y + 35), (puntajes.x+100, y+35), 2)

        y += 30

def mostrar_volver(pantalla, boton_volver, font_input):
    pygame.draw.rect(pantalla, COLOR_AMARILLO, boton_volver)
    font_volver_surface = font_input.render("volver", True, COLOR_GRIS)
    pantalla.blit(font_volver_surface, (boton_volver.x+5, boton_volver.y+5))