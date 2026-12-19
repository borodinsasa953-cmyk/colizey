import pygame
from utils import colors
class Menu:
    def __init__(self,screen):
        self.screen = screen
        self.font = pygame.font.Font(None,72)
        self.small_font = pygame.font.Font(None,60)
        self.clock = pygame.time.Clock()
    
        self.pick1 = ['Воин', 'Маг','Лучник']
        self.pick2 = ['Воин', 'Маг','Лучник']
        self.items = ['Играть', 'Выход']
        self.selected = 0
        self.running = True
        self.result = None
        self.state = 'main'
        self.choice1 = None
        self.choice2 = None
        self.titles = {'main': 'Колизей','pick1':'Игрок 1 выбери бойца','pick2':'Игрок 2 выбери бойца'}
        
    def handle_events(self):
         for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                
                if event.key == pygame.K_DOWN:
                    self.selected = (self.selected + 1)  % len(self.get_items())

                if event.key == pygame.K_UP:
                    if self.selected - 1 < 0:
                        self.selected = len(self.get_items()) - 1
                    else:
                        self.selected -= 1
                if event.key == pygame.K_RETURN:
                    if self.state == 'main':
                        print(self.get_items()[self.selected])
                        if self.get_items()[self.selected] == 'Играть':
                            self.state = 'pick1'
                            self.selected = 0
                        elif self.get_items()[self.selected] == 'Выход':
                            return None
                    elif self.state == 'pick1':
                        self.choice1 = self.get_items()[self.selected]
                        self.state = 'pick2'
                        self.selected = 0
                    elif self.state == 'pick2':
                        self.choice2 = self.get_items()[self.selected]
                        self.selected = 0
                        self.result = (self.choice1,self.choice2)

                    #self.result = self.get_items()[self.selected]
                    
    def draw(self):
        self.screen.fill(colors['BLACK'])
        for num,i in enumerate(self.get_items()):

            title = self.small_font.render(self.titles[self.state],True,colors['WHITE'])
            self.screen.blit(title,(300,50))
            y = 150 + num * 90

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
    def get_items(self):
        if self.state == 'main':
            return self.items
        elif self.state == 'pick1':
            return self.pick1
        elif self.state == 'pick2':
            return self.pick2
        

            