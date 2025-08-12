import pygame  # Import the Pygame library for handling graphics and user input.
import sys  # Import sys to handle system-level functions like exiting the game.

# Initialize Pygame
pygame.init()

# Define screen dimensions
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))  # Create the game window
background_img = pygame.image.load('background.png') # Replace with your image file
background_img = pygame.transform.scale(background_img, (screen_width,screen_height)) # Scale to fit screen
# Set the window title
pygame.display.set_caption("Fastrack wheels game")

# Create a clock object to control frame rate
clock = pygame.time.Clock()

# Game loop
def game_loop():
    running = True
    while running:
    # Check for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # If the user clicks the close button
                running = False  # Exit the loop
        # Clear the screen
    screen.fill((0,0,0))
    pygame.display.update()
    # Control the frame rate
    clock.tick(60)  # Limit to 60 frames per second
game_loop()
# Exit Pygame properly
pygame.quit()
sys.exit()