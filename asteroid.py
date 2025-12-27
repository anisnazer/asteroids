from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_state, log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH) 
    
    def update(self, dt):
        self.position = self.position + self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS :
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            child_1_velocity = self.velocity.rotate(angle)
            child_2_velocity = self.velocity.rotate(-angle)
            child_radius = self.radius - ASTEROID_MIN_RADIUS
            child1 = Asteroid(self.position.x, self.position.y, child_radius)
            child1.velocity = child_1_velocity *1.2
            child2 = Asteroid(self.position.x, self.position.y, child_radius)
            child2.velocity = child_2_velocity *1.2
            
            
            
