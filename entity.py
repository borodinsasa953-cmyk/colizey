import pygame
from utils import colors
class Entity:
    def __init__(self, x,y,width,height,color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
    def get_rect(self):
        return pygame.Rect(self.x,self.y,self.width,self.height)
    def draw(self,screen):
        pygame.draw.rect(screen,self.color,(self.x,self.y,self.width,self.height))
    def move(self,dx,dy, WIDTH, HEIGHT):
            if dx < 0:
                if self.x > 0:
                    self.x += dx
            elif dx > 0:
                 if self.x + dx < WIDTH - self.width:
                      self.x += dx
            if dy < 0:
                if self.y > 0:
                    self.y += dy
            elif dy > 0:
                 if self.y + dy < HEIGHT - self.height:
                      self.y += dy
class Fighter(Entity):
    def __init__(self,x,y,width,heigth,color,hp,speed,direction='right',attack_range=70,damage=30,cooldown = 300):
        super().__init__(x,y,width,heigth,color)
        self.direction = direction
        self.attack_range = attack_range
        self.hp = hp
        self.max_hp = hp
        self.damage = damage
        self.speed = speed
        self.cooldown = cooldown
        self.last_attack_time = 0
        self.hitbox = None
        self.hitbox_color = None
    def take_damage(self,amount):
        self.hp = max(self.hp - amount,0)   
    def attack(self):
        if self.direction == 'left':
            x = self.x - self.attack_range
        elif self.direction == 'right':
            x = self.x + self.width
        y = self.y
        width = self.attack_range
        height = self.height
        rect = pygame.Rect(x,y,width,height)
        return rect
    def is_alive(self):
        return self.hp > 0
    def draw_hp(self,screen):
        x = self.x
        y = self.y - 10 
        width = (self.hp / self.max_hp) * self.width
        if self.hp > self.max_hp / 2:
            color = colors['GREEN']
        else:
            color = colors['RED']
        pygame.draw.rect(screen,color,(x,y,width,5))
class Player(Fighter):
    def __init__(self, x, y, width, heigth, color, hp, speed,name, controls,direction,attack_range=70,damage=10):
        super().__init__(x, y, width, heigth, color, hp, speed,direction,attack_range,damage)
        self.controls = controls
        self.name = name
    def handle_input(self,keys,WIDTH,HEIGTH):
        if keys[self.controls['left']]:
            self.direction = 'left'
            self.move(-self.speed,0,WIDTH,HEIGTH)
            
        if keys[self.controls['right']]:
            self.direction = 'right'
            self.move(self.speed,0,WIDTH,HEIGTH)
        if keys[self.controls['up']]:
            self.move(0,-self.speed,WIDTH,HEIGTH)
        if keys[self.controls['down']]:
            self.move(0,self.speed,WIDTH,HEIGTH)
class Projectile(Entity):
    def __init__(self, x, y, width, height, color,speed,direction,damage,owner):
        super().__init__(x, y, width, height, color)
        self.speed = speed
        self.direction = direction
        self.damage = damage
        self.owner = owner
    def update(self):
        if self.direction == 'left':
            self.x -= self.speed
        elif self.direction == 'right':
            self.x  += self.speed
class Mag(Player):
    def __init__(self, x, y, width, heigth, color, hp, speed, name, controls, direction, attack_range=70, damage=10):
        super().__init__(x, y, width, heigth, color, hp, speed, name, controls, direction, attack_range, damage)
    def attack(self):
        size = 20
        if self.direction == 'right':
            x = self.x + self.width
        elif self.direction == 'left':
            x = self.x - size
        y = self.y
        projectile = Projectile(x,y,size,size,colors['BLUE'],15,self.direction,self.damage,self)
        return projectile