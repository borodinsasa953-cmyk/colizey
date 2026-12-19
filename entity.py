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
    def __init__(self,x,y,width,heigth,color,hp,speed,direction='right',attack_range=70,damage=30,cooldown= 300,super_cooldown = 6000):
        super().__init__(x,y,width,heigth,color)
        self.direction = direction
        self.attack_range = attack_range
        self.hp = hp
        self.max_hp = hp
        self.damage = damage
        self.speed = speed
        self.cooldown = cooldown
        self.last_attack_time = 0
        self.last_super_time = 0
        self.super_cooldown = super_cooldown
        self.hitbox = None
        self.hitbox_color = None
        self.s_hitbox = None
        self.s_hitbox_color = None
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
    def draw_direction(self, screen):
        if self.direction == 'right':
            x1 = self.x + self.width
            y1 = self.y
            x2 = x1
            y2 = self.y + self.height
            x3 = x1 + 10
            y3 = self.y + self.height // 2
        elif self.direction == 'left':
            x1 = self.x
            y1 = self.y
            x2 = x1
            y2 = self.y + self.height
            x3 = x1 - 10
            y3 = self.y  + self.height // 2
        pygame.draw.polygon(screen,colors['WHITE'],[(x1,y1),(x2,y2),(x3,y3)])
    def draw_super(self, screen):
        current_time = pygame.time.get_ticks()
        x = self.x
        y = self.y  + self.height + 5
        cld =  min((current_time - self.last_super_time)/ self.super_cooldown, 1)
        if cld < 1:
            color = colors['GREY']
        else:
            color = colors['YELLOW']
        w = self.width * cld
        pygame.draw.rect(screen,color,(x,y,w,5))

class Player(Fighter):
    def __init__(self, x, y, width, heigth, color, hp, speed,name, controls,direction,attack_range=70,damage=10,cooldown=300,super_cooldown=1):
        super().__init__(x, y, width, heigth, color, hp, speed,direction,attack_range,damage,cooldown=cooldown,super_cooldown=super_cooldown)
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
    def __init__(self, x, y, width, heigth, color, hp, speed, name, controls, direction, attack_range=70, damage=10,cooldown=300,proj_speed=20,super_cooldown=1):
        super().__init__(x, y, width, heigth, color, hp, speed, name, controls, direction, attack_range, damage,cooldown=cooldown,super_cooldown=super_cooldown)
        self.proj_speed = proj_speed
    def attack(self):
        size = 20
        if self.direction == 'right':
            x = self.x + self.width
        elif self.direction == 'left':
            x = self.x - size
        y = self.y
        projectile = Projectile(x,y,size,size,colors['BLUE'],self.proj_speed,self.direction,self.damage,self)
        return projectile
    def super_attack(self):
        size = 100
        if self.direction == 'right':
            x = self.x + self.width
        elif self.direction == 'left':
            x = self.x - size
        y = self.y

        projectile = Projectile(x,y,size,size,colors['YELLOW'],8,self.direction,self.damage * 2,self)

        return projectile
class Knight(Player):
    def __init__(self, x, y, width, heigth, color, hp, speed, name, controls, direction,proj_speed=0, attack_range=70, damage=10, cooldown=300,super_cooldown=1):
        super().__init__(x, y, width, heigth, color, hp, speed, name, controls, direction, attack_range, damage, cooldown,super_cooldown)
    def super_attack(self):
        if self.direction == 'left':
            x = self.x - self.attack_range * 2
        elif self.direction == 'right':
            x = self.x + self.width
        y = self.y
        width = self.attack_range * 2
        height = self.height * 1.5
        rect = pygame.Rect(x,y,width,height)
        return rect
class Archer(Player):
    def __init__(self, x, y, width, heigth, color, hp, speed, name, controls, direction,super_cooldown,proj_speed, attack_range=70, damage=10,cooldown=300):
        super().__init__(x, y, width, heigth, color, hp, speed, name, controls, direction, attack_range, damage, cooldown,super_cooldown=super_cooldown)
        self.proj_speed = proj_speed
    def attack(self):
    
        height = 5
        width = 30
        if self.direction == 'right':
            x = self.x + self.width
        elif self.direction == 'left':
            x = self.x - width
        y = self.y - 30
        projectiles = []
        for i in range(3):
            y += 30
            arrow = Projectile(x,y,width,height,colors['BROWN'],self.proj_speed,self.direction,self.damage,self)
            projectiles.append(arrow)
        return projectiles
    def super_attack(self):
        height = 8
        width = 40
        if self.direction == 'right':
            x = self.x + self.width
        elif self.direction == 'left':
            x = self.x - width 
        y = self.y - 30
        projectiles = []
        for i in range(5):
            y += 30
            arrow = Projectile(x,y,width,height,colors['YELLOW'],self.proj_speed * 2,self.direction,self.damage * 1.3,self)
            projectiles.append(arrow)
        return projectiles