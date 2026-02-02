import pygame

from constants import LINE_WIDTH
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
            super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen, 
            "red", 
            self.position, #(self.position.x,self.position.y),
            self.radius,
            width = LINE_WIDTH,
        )
    

    def update(self, dt):
        self.position += ( self.velocity.x * dt , self.velocity.y * dt ) 

