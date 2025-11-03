import pygame
import sys
from paddle import Paddle
from ball import Ball
from brick import Brick
from scoreboard import Scoreboard

# --- Constants ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
ROWS = 5
COLS = 8
BRICK_WIDTH = 80
BRICK_HEIGHT = 30
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
COLORS = [(255, 0, 0), (255, 165, 0), (255, 255, 0),
          (0, 128, 0), (0, 0, 255)]

class BreakoutGame:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Breakout Game (Day 87)")
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.paddle = Paddle(SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT - 30, 100, 15, (200, 200, 200))
        self.ball = Ball(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50, 8, (255, 255, 255))
        self.bricks = self.create_bricks()
        self.scoreboard = Scoreboard()
        self.running = True

    def create_bricks(self):
        bricks = []
        for row in range(ROWS):
            for col in range(COLS):
                x = col * (BRICK_WIDTH + 10) + 35
                y = row * (BRICK_HEIGHT + 10) + 50
                color = COLORS[row % len(COLORS)]
                bricks.append(Brick(x, y, BRICK_WIDTH, BRICK_HEIGHT, color))
        return bricks

    def reset_game(self):
        self.ball.reset(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50)
        self.bricks = self.create_bricks()
        self.scoreboard.reset()

    def handle_collisions(self):
        # Ball-wall collisions
        if self.ball.rect.left <= 0 or self.ball.rect.right >= SCREEN_WIDTH:
            self.ball.speed_x *= -1
        if self.ball.rect.top <= 0:
            self.ball.speed_y *= -1
        if self.ball.rect.bottom >= SCREEN_HEIGHT:
            self.reset_game()

        # Ball-paddle collision
        if self.ball.rect.colliderect(self.paddle.rect):
            self.ball.speed_y *= -1

        # Ball-brick collision
        for brick in self.bricks[:]:
            if self.ball.rect.colliderect(brick.rect):
                self.bricks.remove(brick)
                self.ball.speed_y *= -1
                self.scoreboard.increase_score()

    def draw(self):
        self.screen.fill(BLACK)
        self.paddle.draw(self.screen)
        self.ball.draw(self.screen)
        for brick in self.bricks:
            brick.draw(self.screen)
        self.scoreboard.draw(self.screen)
        pygame.display.flip()

    def run(self):
        while self.running:
            self.clock.tick(60)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.scoreboard.save_high_score()
                    pygame.quit()
                    sys.exit()

            self.paddle.move()
            self.ball.move()
            self.handle_collisions()
            self.draw()
