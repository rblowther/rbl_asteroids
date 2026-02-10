import pygame
import random

from logger import log_state, log_event
from constants import *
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
    
    #def rotate(self, dt):
    #    self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        self.position += ( self.velocity.x * dt , self.velocity.y * dt )
    

    def split(self):
        old_radius = self.radius
        self.kill()
        if old_radius <= ASTEROID_MIN_RADIUS:
             return
        log_event("asteroid_split")
        rotate_angle = random.uniform(20, 50)
        new_radius = old_radius - ASTEROID_MIN_RADIUS

        new_asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid_1.velocity = self.velocity.rotate(rotate_angle) * 1.2

        new_asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid_2.velocity = self.velocity.rotate(-rotate_angle) * 1.2



#        self.position += ( self.velocity.x * dt , self.velocity.y * dt )
