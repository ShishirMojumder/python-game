import pygame
import random
import sys

# Initialize
pygame.init()

# Screen settings
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Clone")

# Colors
WHITE = (255, 255, 255)
BLUE = (135, 206, 250)
GREEN = (0, 200, 0)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)

# Game settings
gravity = 0.5
bird_jump = -8
pipe_gap = 150
pipe_width = 60
pipe_speed = 4

# Bird
bird_size = 30
bird_x = 50
bird_y = HEIGHT // 2
bird_vel = 0

# Pipes list
pipes = []

# Score
score = 0
font = pygame.font.Font(None, 36)

# Clock
clock = pygame.time.Clock()

def create_pipe():
    """Generate new pipe with random gap position"""
    height_top = random.randint(50, HEIGHT - pipe_gap - 100)
    pipe_top = pygame.Rect(WIDTH, 0, pipe_width, height_top)
    pipe_bottom = pygame.Rect(WIDTH, height_top + pipe_gap, pipe_width, HEIGHT - height_top - pipe_gap)
    return pipe_top, pipe_bottom

def draw_bird(x, y):
    pygame.draw.ellipse(screen, YELLOW, (x, y, bird_size, bird_size))

def draw_pipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, pipe)

# Start with 1 pipe
pipes.extend(create_pipe())

running = True
while running:
    clock.tick(60)
    screen.fill(BLUE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_vel = bird_jump

    # Gravity effect
    bird_vel += gravity
    bird_y += bird_vel

    # Move pipes
    for pipe in pipes:
        pipe.x -= pipe_speed

    # Remove off-screen pipes & add new ones
    if pipes[0].x + pipe_width < 0:
        pipes.pop(0)
        pipes.pop(0)
        pipes.extend(create_pipe())
        score += 1

    # Draw bird and pipes
    draw_bird(bird_x, bird_y)
    draw_pipes(pipes)

    # Score display
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # Collision detection
    bird_rect = pygame.Rect(bird_x, bird_y, bird_size, bird_size)
    for pipe in pipes:
        if bird_rect.colliderect(pipe):
            running = False

    # Ground & ceiling collision
    if bird_y <= 0 or bird_y + bird_size >= HEIGHT:
        running = False

    pygame.display.flip()

pygame.quit()
sys.exit()
      