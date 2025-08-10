import pygame
import random
import sys

pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Diamond Catcher")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BASKET_COLOR = (255, 100, 0)
DIAMOND_COLOR = (0, 200, 255)
BUTTON_COLOR = (180, 180, 180)
BUTTON_HOVER = (150, 150, 150)

# Basket settings
basket_width = 100
basket_height = 20
basket_speed = 8
basket = pygame.Rect(WIDTH // 2 - basket_width // 2, HEIGHT - 60, basket_width, basket_height)

# Diamond settings
diamond_size = 30
diamond_speed = 5
diamond = pygame.Rect(random.randint(0, WIDTH - diamond_size), 0, diamond_size, diamond_size)

# Score
score = 0
font = pygame.font.Font(None, 36)

# Buttons
button_font = pygame.font.Font(None, 32)
pause_button = pygame.Rect(10, 10, 100, 40)
restart_button = pygame.Rect(120, 10, 100, 40)
exit_button = pygame.Rect(230, 10, 100, 40)

# Game state
paused = False
clock = pygame.time.Clock()

def draw_button(rect, text):
    """Draws a button with hover effect"""
    mouse_pos = pygame.mouse.get_pos()
    if rect.collidepoint(mouse_pos):
        pygame.draw.rect(screen, BUTTON_HOVER, rect)
    else:
        pygame.draw.rect(screen, BUTTON_COLOR, rect)
    pygame.draw.rect(screen, BLACK, rect, 2)  # Border
    text_surf = button_font.render(text, True, BLACK)
    text_rect = text_surf.get_rect(center=rect.center)
    screen.blit(text_surf, text_rect)

def reset_game():
    """Resets the game variables"""
    global score, basket, diamond, paused
    score = 0
    basket.x = WIDTH // 2 - basket_width // 2
    basket.y = HEIGHT - 60
    diamond.x = random.randint(0, WIDTH - diamond_size)
    diamond.y = 0
    paused = False

# Game loop
running = True
while running:
    clock.tick(60)
    screen.fill(WHITE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if pause_button.collidepoint(event.pos):
                paused = not paused
            elif restart_button.collidepoint(event.pos):
                reset_game()
            elif exit_button.collidepoint(event.pos):
                running = False

    # Draw UI buttons
    draw_button(pause_button, "Pause" if not paused else "Resume")
    draw_button(restart_button, "Restart")
    draw_button(exit_button, "Exit")

    if not paused:
        # Key presses for basket movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and basket.left > 0:
            basket.x -= basket_speed
        if keys[pygame.K_RIGHT] and basket.right < WIDTH:
            basket.x += basket_speed

        # Move diamond down
        diamond.y += diamond_speed

        # Check collision (catch)
        if basket.colliderect(diamond):
            score += 1
            diamond.x = random.randint(0, WIDTH - diamond_size)
            diamond.y = 0

        # Missed diamond
        if diamond.y > HEIGHT:
            score -= 1
            diamond.x = random.randint(0, WIDTH - diamond_size)
            diamond.y = 0

    # Draw basket
    pygame.draw.rect(screen, BASKET_COLOR, basket)

    # Draw diamond
    pygame.draw.ellipse(screen, DIAMOND_COLOR, diamond)

    # Draw score
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (WIDTH - 150, 20))

    pygame.display.flip()

pygame.quit()
sys.exit()
