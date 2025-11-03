import pygame
import os

WHITE = (255, 255, 255)
FONT = "freesansbold.ttf"

class Scoreboard:
    def __init__(self):
        self.score = 0
        self.high_score = self.load_high_score()
        self.font = pygame.font.Font(FONT, 20)

    def increase_score(self):
        self.score += 10

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
        self.score = 0

    def load_high_score(self):
        if os.path.exists("data.txt"):
            with open("data.txt", "r") as file:
                return int(file.read())
        return 0

    def save_high_score(self):
        with open("data.txt", "w") as file:
            file.write(str(self.high_score))

    def draw(self, screen):
        score_text = self.font.render(f"Score: {self.score}  High Score: {self.high_score}", True, WHITE)
        screen.blit(score_text, (20, 10))
