import pygame
from constants import LINE_WIDTH,SCREEN_WIDTH,SCREEN_HEIGHT,ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event
import random

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
        
        
        
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        random_angle = random.uniform(20,50)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return self.kill()
        else:
            log_event("asteroid_split")
            v1 = self.velocity.rotate(random_angle)
            v2 = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            first = Asteroid(self.position.x, self.position.y,new_radius)
            second = Asteroid(self.position.x, self.position.y, new_radius)
            
            first.velocity = v1 * 1.2
            second.velocity = v2 * 1.2





        

        