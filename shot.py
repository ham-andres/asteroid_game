from circleshape import CircleShape
from constants import LINE_WIDTH
import pygame

# copied from asteroid class right now 

class Shot(CircleShape,pygame.sprite.Sprite):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
        pygame.sprite.Sprite.__init__(self)
        
        
        
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity * dt