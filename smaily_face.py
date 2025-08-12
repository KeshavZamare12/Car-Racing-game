import pygame

# Initialize Pygame
pygame.init()

# Set up the display
width, height = 400, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Smiley Face")
yellow = (255, 255, 0) # Yellow for the face
black = (0, 0, 0)
face_center = (200, 200) # Center of the face

face_radius = 150 # Radius of the face

eye_radius = 20 # Radius of the eyes

eye_left_pos = (150, 150) # Position of the left eye

eye_right_pos = (250, 150) # Position of the right eye

smile_start = (120, 230) # Start point of the smile

smile_end = (280, 230) # End point of the smile

running = True

while running:

# Check for events

    for event in pygame.event.get():

        if event.type == pygame.QUIT: # Close the window

            running = False

# Fill the background with white

    screen.fill((255, 255, 255))

# Draw the face (yellow circle)

    pygame.draw.circle(screen, yellow, face_center, face_radius)

# Draw the eyes (black circles)

    pygame.draw.circle(screen, black, eye_left_pos, eye_radius)

    pygame.draw.circle(screen, black, eye_right_pos, eye_radius)

# Draw the smile (arc)

    pygame.draw.arc(screen, black, pygame.Rect(120, 200, 160, 80), 3.14, 0, 5)

# Update the display to show the drawings

    pygame.display.update()

# Quit Pygame

pygame.quit()