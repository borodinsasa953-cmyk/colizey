from utils import colors
import pygame
from entity import Projectile
class Arena:
    def  __init__(self,screen,fighters):
        self.fighters = fighters
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None,72)
        self.running = True
        self.winner = None
        self.hitbox = None
        self.projectiles = []
    def update(self):
        key = pygame.key.get_pressed()
        width = self.screen.get_width()
        height = self.screen.get_height()
        for proj in self.projectiles[:]:
            proj.update()
        for proj in self.projectiles[:]:
            for f in self.fighters:
                if f != proj.owner and proj.get_rect().colliderect(f.get_rect()):
                    f.take_damage(proj.damage)
                    self.projectiles.remove(proj)
                    break
        self.projectiles = [p for p in self.projectiles if 0 < p.x < self.screen.get_width()]

        for f in self.fighters:
             f.handle_input(key,width,height)
        
        if not self.fighters[0].is_alive():
            self.winner = self.fighters[1]
        elif not self.fighters[1].is_alive():
            self.winner = self.fighters[0]

    def try_attack(self,attacker,defender):
        current_time = pygame.time.get_ticks()
        if current_time - attacker.last_attack_time > attacker.cooldown:
            hitbox = attacker.attack()
            if isinstance(hitbox,list):
                self.projectiles.extend(hitbox)
            if isinstance(hitbox,Projectile):
                self.projectiles.append(hitbox)
            attacker.hitbox = hitbox
            attacker.hitbox_color = colors['RED']
            if not isinstance(hitbox,list):
                if not isinstance(hitbox,Projectile):
                    if hitbox.colliderect(defender.get_rect()):
                        attacker.hitbox = hitbox
                        attacker.hitbox_color = colors['GREEN']
                        defender.take_damage(attacker.damage)
            attacker.last_attack_time = pygame.time.get_ticks()
    def try_super_attack(self,attacker,defender):
        current_time = pygame.time.get_ticks()
        if current_time - attacker.last_super_time > attacker.super_cooldown:
            hitbox = attacker.super_attack()
            if isinstance(hitbox,list):
                self.projectiles.extend(hitbox)
            if isinstance(hitbox,Projectile):
                self.projectiles.append(hitbox)
            attacker.s_hitbox = hitbox
            attacker.s_hitbox_color = colors['RED']
            if not isinstance(hitbox,list):
                if not isinstance(hitbox,Projectile):
                    if hitbox.colliderect(defender.get_rect()):
                        attacker.s_hitbox = hitbox
                        attacker.s_hitbox_color = colors['GREEN']
                        defender.take_damage(attacker.damage * 2)
            attacker.last_super_time = pygame.time.get_ticks()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                        self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == self.fighters[0].controls['attack']:
                    self.try_attack(self.fighters[0],self.fighters[1])
                if event.key == self.fighters[1].controls['attack']:
                    self.try_attack(self.fighters[1],self.fighters[0])
                if event.key == self.fighters[0].controls['super_attack']:
                    self.try_super_attack(self.fighters[0],self.fighters[1])
                if event.key == self.fighters[1].controls['super_attack']:
                    self.try_super_attack(self.fighters[1],self.fighters[0])
                
    def draw(self):
        self.screen.fill(colors['BLACK'])
        for f in self.fighters:
            f.draw(self.screen)
            f.draw_direction(self.screen)
            f.draw_hp(self.screen)
            f.draw_super(self.screen)

            if f.hitbox is not None and pygame.time.get_ticks() - f.last_attack_time < 100:
                if isinstance(f.hitbox, pygame.Rect):
                    pygame.draw.rect(self.screen,f.hitbox_color,f.hitbox,2)
            if f.s_hitbox is not None and pygame.time.get_ticks() - f.last_super_time < 100:
                if isinstance(f.s_hitbox,pygame.Rect):
                    pygame.draw.rect(self.screen,f.s_hitbox_color,f.s_hitbox,2)
        for p in self.projectiles:
            pygame.draw.rect(self.screen,p.color,(p.x,p.y,p.width,p.height))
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
