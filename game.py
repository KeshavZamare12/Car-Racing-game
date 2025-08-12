import pygame

# Initialize Pygame
pygame.init()

# Set up the display
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Smiley Face Movement")

# Define colors
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)

# Define smiley face parameters
smiley_radius = 50
smiley_x = 300
smiley_y = 300
smiley_speed = 5

# Create a clock object to control the frame rate
clock = pygame.time.Clock()


# Function to draw the smiley face
def draw_smiley(x, y):
    # Draw face
    pygame.draw.circle(screen, YELLOW, (x, y), smiley_radius)
    # Draw eyes
    pygame.draw.circle(screen, BLACK, (x - 20, y - 20), 8)
    pygame.draw.circle(screen, BLACK, (x + 20, y - 20), 8)
    # Draw mouth
    pygame.draw.arc(screen, BLACK, (x - 25, y - 10, 50, 30), 3.14, 0, 2)


# Main game loop
running = True
while running:
    screen.fill(WHITE)  # Fill the screen with white background

    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

            # Get the key states
    keys = pygame.key.get_pressed()

    # Move smiley face based on arrow keys
    if keys[pygame.K_LEFT]:
        smiley_x -= smiley_speed
    if keys[pygame.K_RIGHT]:
        smiley_x += smiley_speed
    if keys[pygame.K_UP]:
        smiley_y -= smiley_speed
    if keys[pygame.K_DOWN]:
        smiley_y += smiley_speed

        # Draw the smiley face at the updated position
    draw_smiley(smiley_x, smiley_y)

    # Update the display
    pygame.display.update()

    # Control the frame rate
    clock.tick(30)

# Quit Pygame
pygame.quit()