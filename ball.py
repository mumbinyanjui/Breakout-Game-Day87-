import pygame
import random

class Ball:
    def __init__(self, x, y, radius, color):
        self.rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)
        self.color = color
        self.speed_x = random.choice([-4, 4])
        self.speed_y = -4
        self.radius = radius

    def move(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.rect.center, self.radius)

    def reset(self, x, y):
        self.rect.center = (x, y)
        self.speed_x = random.choice([-4, 4])
        self.speed_y = -4
