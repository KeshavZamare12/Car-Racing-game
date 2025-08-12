import pygame  # Import the Pygame library for handling graphics and user input.
import sys  # Import sys to handle system-level functions like exiting the game.
import  random
import  time






# Initialize Pygame
pygame.init()
pygame.mixer.init()
# Define screen dimensions
screen_width = 1000
screen_height = 700
score = 0
font = pygame.font.SysFont(None, 55)  # Font size 55
bg_y1 = 0 # Position of the first background
bg_y2 = -screen_height # Position of the second background (above the first one)
screen = pygame.display.set_mode((screen_width, screen_height))  # Create the game window
background_img = pygame.image.load('background.png') # Replace with your image file
background_img = pygame.transform.scale(background_img, (screen_width,screen_height)) # Scale to fit screen
car_img = pygame.image.load(r'Car_Image1.png')  # Replace with your car image file
car_width, car_height = 200,150  # Define car size
car_img = pygame.transform.scale(car_img, (car_width, car_height))  # Scale car image
car_x = screen_width // 2 - car_width // 2  # Center the car horizontally
car_y = screen_height - car_height + 20  # Position the car near the bottom
car_speed = 10


obstacle_img = pygame.image.load('Obstacle2.png')
obstacle_width, obstacle_height = 100, 100
obstacle_img = pygame.transform.scale(obstacle_img, (obstacle_width, obstacle_height))


obstacle_list = []
obstacle_speed = 7
last_speed_increase_time = time.time()
base_increment_interval = 5 # Increase speed every 5 seconds


pygame.mixer.music.load(r"C:\Users\kesha\Downloads\race.mp3")
pygame.mixer.music.play(-1)


crash_sound= pygame.mixer.Sound(r"C:\Users\kesha\Downloads\crash.mp3")




hbuffer = 10 # Horizontal buffer
wbuffer = 60 # Vertical buffer
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
# Set the window title
pygame.display.set_caption("Fastrack wheels game")


# Create a clock object to control frame rate
clock = pygame.time.Clock()


def display_game_over():
    screen.fill(BLACK)
    game_over_text = font.render("Game Over! press R to Restart", True, WHITE)
    screen.blit(game_over_text, (screen_width // 2 - game_over_text.get_width() // 2, screen_height // 2 - 50))


def draw_obstacle(obstacle_x, obstacle_y):
    screen.blit(obstacle_img, (obstacle_x, obstacle_y))
def update_background():
   global bg_y1, bg_y2
   bg_y1 += 5  # Move the first background down
   bg_y2 += 5  # Move the second background down
   if bg_y1 >= screen_height:  # Reset when the first background goes off-screen
       bg_y1 = -screen_height
   if bg_y2 >= screen_height:  # Reset when the second background goes off-screen
        bg_y2 = -screen_height


def draw_car(x, y,car_img):
   screen.blit(car_img, (x, y))


def update_car_position(keys):
   global car_x
   if keys[pygame.K_LEFT]:
       car_x -= car_speed  # Move left
   if keys[pygame.K_RIGHT]:
       car_x += car_speed  # Move right


def display_score(score):
   global high_score
   if score >5:
       score_text = font.render(f"Score: {score}", True, (255,0,0))
       screen.blit(score_text, (10, 10))
   else:
       score_text = font.render(f"Score: {score}", True, WHITE)
       screen.blit(score_text, (10, 10))
   hs_text = font.render(f"High Score: {high_score}", True, WHITE)
   screen.blit(hs_text, (740, 10))


def read_highscore():
   f = open("high.txt", "r")
   highscore =f.read()
   f.close()
   return highscore
def save_high_score(high_score):
   f = open("high.txt", "w")
   f.write(str(high_score))
   f.close()


def reset_game():
   global car_x, car_y, obstacle_list, obstacle_speed, bg_y1, bg_y2, score,high_score
   car_x = screen_width // 2 - car_width // 2
   car_y = screen_height - car_height - 20
   obstacle_list.clear()
   bg_y1 = 0
   bg_y2 = -screen_height
   score = 0
   obstacle_speed=7
   pygame.mixer.music.play(-1)
   game_loop()


def update_speed():
   global obstacle_speed, last_speed_increase_time
   current_time = time.time()
   if current_time - last_speed_increase_time > base_increment_interval:
       obstacle_speed += 1
       last_speed_increase_time = current_time


high_score=int(read_highscore())
# Game loop
def game_loop():
   global bg_y1, bg_y2,background_img,car_x,car_y,car_img,score,obstacle_list,high_score,crash_sound
   obstacle_timer = 0
   running = True
   while running:
   # Check for events
       for event in pygame.event.get():
           if event.type == pygame.QUIT:  # If the user clicks the close button
               running = False  # Exit the loop
       # Clear the screen
       update_background()


       screen.blit(background_img, (0, bg_y1))  # Draw the first background
       screen.blit(background_img, (0, bg_y2))  # Draw the second background to create the scrolling effect
       draw_car(car_x, car_y, car_img)
       keys = pygame.key.get_pressed()
       update_car_position(keys)
       if car_x < 0:
           car_x = 0
       elif car_x > screen_width - car_width:
           car_x = screen_width - car_width


       update_speed()
       if obstacle_timer == 0:
           obstacle_x = random.randint(0, screen_width - obstacle_width)
           obstacle_list.append([obstacle_x, -obstacle_height])
           obstacle_timer = random.randint(30, 50)  # Controls the frequency of obstacles
       else:
           obstacle_timer -= 1
       obstacles_to_remove = []
       for obs in obstacle_list:
           obs[1] += obstacle_speed
           if obs[1] > screen_height:
               score += 1
               obstacles_to_remove.append(obs)
       display_score(score)
       for obs in obstacles_to_remove:
           obstacle_list.remove(obs)
       for obs in obstacle_list:
           draw_obstacle(obs[0], obs[1])
       pygame.display.update()
       # Control the frame rate
       clock.tick(60)
       if score > high_score:
           high_score = score


       # Limit to 60 frames per second
       crashed=False
       for obs in obstacle_list:
           if (car_x + wbuffer < obs[0] + obstacle_width and car_x + car_width - wbuffer > obs[0] and
               car_y + hbuffer < obs[1] + obstacle_height and car_y + car_height - hbuffer > obs[1]):
               crashed = True
               pygame.mixer.music.stop()  # Stop background music
               crash_sound.play()
               break
       if crashed:
           display_game_over()
           pygame.display.update()
           while True:
               for event in pygame.event.get():
                   if event.type == pygame.QUIT:
                       save_high_score(high_score)
                       pygame.quit()
                       exit()
                   if event.type == pygame.KEYDOWN:
                       if event.key == pygame.K_r:
                           reset_game()  # Restart the game
                           return


game_loop()
# Exit Pygame properly
pygame.quit()
sys.exit()



