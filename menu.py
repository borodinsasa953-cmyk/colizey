import pygame
from utils import colors
class Menu:
    def __init__(self,screen):
        self.screen = screen
        self.font = pygame.font.Font(None,72)
        self.clock = pygame.time.Clock()
        self.items = ['Играть', 'Выход']
        self.selected = 0
        self.running = True
        self.result = None
    def handle_events(self):
         for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    self.selected = (self.selected + 1)  % len(self.items)

                if event.key == pygame.K_UP:
                    if self.selected - 1 < 0:
                        self.selected = len(self.items) - 1
                    else:
                        self.selected -= 1
                if event.key == pygame.K_RETURN:
                    print(self.items[self.selected])
                    self.result = self.items[self.selected]
                    
    def draw(self):
        self.screen.fill(colors['BLACK'])
        for num,i in enumerate(self.items):
            y = 10 + num * 90
            if num == self.selected:
                text = self.font.render(i,True,colors['YELLOW'])
            else:
                text = self.font.render(i,True,colors['WHITE'])
            self.screen.blit(text,(300,y))
        pygame.display.flip()
    def run(self):
        while self.running:
            self.handle_events()
            self.draw()
            self.clock.tick(60) 
            if self.result is not None:
                return self.result
            