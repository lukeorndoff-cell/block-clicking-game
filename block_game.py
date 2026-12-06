import os
import random
import pygame
from sys import exit

pygame.init()

# pb saving
BEST_FILE = "best_score.txt"

def load_best():
    if os.path.exists(BEST_FILE):
        try:
            with open(BEST_FILE, "r") as f:
                return int(f.read().strip())
        except ValueError:
            return 0
    return 0

def save_best(value):
    with open(BEST_FILE, "w") as f:
        f.write(str(value))

# setup
screen = pygame.display.set_mode((1200, 800))
pygame.display.set_caption("Block game")
clock = pygame.time.Clock()

spot1 = pygame.Rect(random.randint(50, 1100), random.randint(50, 700), 100, 100)
spot2 = pygame.Rect(random.randint(50, 1100), random.randint(50, 700), 50, 50)
spot3 = pygame.Rect(random.randint(50, 1100), random.randint(50, 700), 10, 10)
powerup = pygame.Rect(random.randint(50, 1100), random.randint(50, 700), 100, 100)

spot1color = (255, 0, 0)
spot2color = (0, 255, 0)
spot3color = (0, 0, 255)
powerupcolor = (255, 255, 0)

score = 0
best = load_best()
timer = 1.000
tick_number = 0
powerup_exists = 0

text_color = (255, 255, 255)
font = pygame.font.SysFont("Arial", 50)
text_location = (525, 50)
timer_location = (525, 100)
best_location = (0, 0)

def end_game():
    global best
    if score > best:
        best = score
        save_best(best)
        print("New personal best: " + str(score))
    else:
        print("Your final score: " + str(score) + " (best: " + str(best) + ")")
    pygame.quit()
    exit()

# game loop
while True:

    tick_number += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            end_game()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if spot1.collidepoint(event.pos):
                spot1 = pygame.Rect(random.randint(50, 1100), random.randint(50, 700), 100, 100)
                score += 1
            elif spot2.collidepoint(event.pos):
                spot2 = pygame.Rect(random.randint(50, 1100), random.randint(50, 700), 50, 50)
                score += 2
            elif spot3.collidepoint(event.pos):
                spot3 = pygame.Rect(random.randint(50, 1100), random.randint(50, 700), 10, 10)
                score += 3
            elif powerup_exists == 1 and powerup.collidepoint(event.pos):
                powerup = pygame.Rect(random.randint(50, 1100), random.randint(50, 700), 100, 100)
                powerup_exists = 0
                timer += 0.1

    if tick_number % 10 == 0:
        timer -= 0.01
        if random.randint(1, 10) == 1 and powerup_exists == 0:
            powerup_exists = 1

    if timer <= 0:
        end_game()

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, spot1color, spot1)
    pygame.draw.rect(screen, spot2color, spot2)
    pygame.draw.rect(screen, spot3color, spot3)
    if powerup_exists == 1:
        pygame.draw.rect(screen, powerupcolor, powerup)
    screen.blit(font.render("Score: " + str(score), True, text_color), text_location)
    screen.blit(font.render("Time: " + str(round(timer, 3)), True, text_color), timer_location)
    screen.blit(font.render("Best: " + str(best), True, text_color), best_location)

    pygame.display.update()
    clock.tick(60)