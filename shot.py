from constants import *
from circleshape import CircleShape
import pygame

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self,surf):
        pygame.draw.circle(surf,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity*dt
