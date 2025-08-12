import pygame  # Import the Pygame library for handling graphics and user input.
import sys  # Import sys to handle system-level functions like exiting the game.

# Initialize Pygame
pygame.init()

# Define screen dimensions
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))  # Create the game window

# Set the window title
pygame.display.set_caption("Moving Rectangle Game")

# Define colors
WHITE = (255, 255, 255)  # Background color
RED = (255, 0, 0)  # Color of the rectangle

# Define initial rectangle position and speed
x, y = 375, 275  # Start near the center of the screen
speed = 5  # Pixels moved per frame
size = 50  # Initial size of the rectangle

# Create a clock object to control frame rate
clock = pygame.time.Clock()

# Game loop
running = True
while running:
    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # If the user clicks the close button
            running = False  # Exit the loop
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:  # Increase size when space bar is pressed
                size += 10
            elif event.key == pygame.K_s and size > 10:  # Decrease size when 'S' is pressed
                size -= 10

                # Check for key presses
    keys = pygame.key.get_pressed()  # Get the state of all keys
    if keys[pygame.K_LEFT] and x > 0:  # Move left with boundary check
        x -= speed

    if keys[pygame.K_RIGHT] and x < screen_width - size:  # Move right with boundary check
        x += speed

    if keys[pygame.K_UP] and y > 0:  # Move up with boundary check
        y -= speed

    if keys[pygame.K_DOWN] and y < screen_height - size:  # Move down with boundary check
        y += speed

        # Clear the screen
    screen.fill(WHITE)

    # Draw the rectangle at the new position
    pygame.draw.rect(screen, RED, (x, y, size, size))

    # Update the display to reflect the new positions
    pygame.display.update()

    # Control the frame rate
    clock.tick(60)  # Limit to 60 frames per second

# Exit Pygame properly
pygame.quit()
sys.exit()