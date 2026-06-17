from p5 import *
from classes.clases import *
from models.models import Ventana

MAX_WIDTH = 800
MAX_HEIGHT = 700
ventana1 = None

def setup():
    global ventana1
    size(MAX_WIDTH, MAX_HEIGHT)
    
    # ESCALAS 
    # Escala 1.0
    #ventana1 = Ventana(escala = 1.0)
    
    # Escala 2.0
    ventana1 = Ventana(escala = 2.0)
    
    # Escala 0.5
    #ventana1 = Ventana(escala = 0.5)

def draw():
    background(220)
    ventana1.dibujar()

run()
