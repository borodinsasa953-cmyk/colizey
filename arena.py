from utils import colors
import pygame
class Arena:
    def  __init__(self,screen,fighters):
        self.fighters = fighters
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None,72)
        self.running = True
        self.winner = None
    def update(self):
        key = pygame.key.get_pressed()
        width = self.screen.get_width()
        height = self.screen.get_height()
        for f in self.fighters:
             f.handle_input(key,width,height)
        
        if not self.fighters[0].is_alive():
            self.winner = self.fighters[1]
        elif not self.fighters[1].is_alive():
            self.winner = self.fighters[0]

    def try_attack(self,attacker,defender):
        current_time = pygame.time.get_ticks()
        if current_time - attacker.last_attack_time > 300:
            hitbox = attacker.attack()
            pygame.draw.rect(self.screen,colors['RED'],hitbox,2)
            if hitbox.colliderect(defender.get_rect()):
                pygame.draw.rect(self.screen,colors['GREEN'],hitbox,2)
                defender.take_damage(attacker.damage)
            attacker.last_attack_time = pygame.time.get_ticks()
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                        self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == self.fighters[0].controls['attack']:
                    self.try_attack(self.fighters[0],self.fighters[1])
                if event.key == self.fighters[1].controls['attack']:
                    self.try_attack(self.fighters[1],self.fighters[0])
    def draw(self):
        self.screen.fill(colors['BLACK'])
        for f in self.fighters:
            f.draw(self.screen)
        
            f.draw_hp(self.screen)
        if self.winner is not None:
            text = self.font.render(f'Победил {self.winner.name}!',True,colors['WHITE'])
            self.screen.blit(text,(200,250))
        pygame.display.flip()
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            if self.winner is not  None:
                pygame.time.wait(3000)
                self.running = False
            self.clock.tick(60) 
