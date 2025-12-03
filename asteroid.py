import pygame
from constants import LINE_WIDTH,SCREEN_WIDTH,SCREEN_HEIGHT
from circleshape import CircleShape

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
        
        
        
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity * dt
        