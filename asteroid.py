from circleshape import CircleShape
from constants import *
from logger import log_event
from random import uniform
import pygame

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self,surf):
        pygame.draw.circle(surf,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity*dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rangle = uniform(20,50)
        ang1 = self.velocity.rotate(rangle)*1.2
        ang2 = self.velocity.rotate(-rangle)*1.2

        asteroid1 = Asteroid(self.position[0],self.position[1],self.radius - ASTEROID_MIN_RADIUS)
        asteroid2 = Asteroid(self.position[0],self.position[1],self.radius - ASTEROID_MIN_RADIUS)
        asteroid1.velocity = ang1
        asteroid2.velocity = ang2

        


