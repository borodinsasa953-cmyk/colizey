import pygame
import sys
from entity import Player,Mag,Projectile
from arena import Arena
from utils import colors
from menu import Menu

pygame.init()

WIDHT = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDHT, HEIGHT))
pygame.display.set_caption("Колизей: Симулятор Боев")

menu = Menu(screen)
result = menu.run()
print (repr(result))
if result == 'Играть':
    player1_controls = {
        "left": pygame.K_a,
        "right": pygame.K_d,
        "up": pygame.K_w,
        "down": pygame.K_s,
        'attack': pygame.K_e
    }
    player2_controls = {
        "left": pygame.K_LEFT,
        "right": pygame.K_RIGHT,
        "up": pygame.K_UP,
        "down": pygame.K_DOWN,
        'attack':pygame.K_RCTRL
    }

    player1 = Mag(x=100, y=300, width=50, heigth=50, color=colors['RED'], hp=100, speed=7, name="Саня",  controls=player1_controls,direction='right',attack_range=50,damage=10)

    player2 = Player(x=300, y=300, width=50, heigth=50, color=colors['GREEN'], hp=120, speed=15, name="Рома",  controls=player2_controls,direction='left',attack_range=50,damage=12)

    players = [player1,player2]
    arena =   Arena(screen,players)
    arena.run()


if result == 'Выход' or result == None:
    pygame.quit()
    sys.exit()
