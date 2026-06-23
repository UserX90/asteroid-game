import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random
class Asteroid(CircleShape):
    def __init__(self,x:float,y:float,radius:float) -> None:
        super().__init__(x,y,radius)
        
    def draw(self,screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position,self.radius, LINE_WIDTH)
        
    def update(self,dt:float) -> None:
        self.position+=self.velocity*dt
        
    def split(self) ->None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            old_radius = self.radius
            log_event("asteroid_split")
            vector_1= self.velocity.rotate(random.uniform(20,50))
            vector_2= self.velocity.rotate(-random.uniform(20,50))
            new_radius = old_radius - ASTEROID_MIN_RADIUS
            first_asteroid = Asteroid(self.position.x,self.position.y,new_radius)
            first_asteroid.velocity = vector_1 *1.2
            second_asteroid = Asteroid(self.position.x,self.position.y,new_radius)
            second_asteroid.velocity = vector_2*1.2