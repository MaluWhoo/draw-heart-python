import pgzrun
import turtle

WIDTH = 500 # Largura
HEIGHT = 500 # Altura

t = turtle.Turtle() # Desenha

def draw():
    screen.clear()

    t.pencolor ("pink") #Cor da caneta
    t.pensize (10) #Size

    t.setpos(80,100,) #Linha de baixo, onde começa a desenhar
    t.setheading (45) #Rotaciona o cursor/pincel
    t.circle(50, 200) #Contorno do desenho

    t.setheading (120) #Segunda parte do desenho
    t.circle(50, 200)
    t.setpos(0, 0)

pgzrun.go() # Ultima linha. Tag de fechamento