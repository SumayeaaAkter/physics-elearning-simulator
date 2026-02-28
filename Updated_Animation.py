import pygame
import json

# reads shared variables
def read_data():
 with open("shared_data.json", "r") as f:
    data = json.load(f)
    return data

pygame.init()

# window dimensions
screen_width = 800
screen_height = 400
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("F = ma Simulation")

# define colours
white = (255, 255, 255)
blue = (0, 0, 255)

# create object
circle_radius = 20
x_position = 50
y_position = screen_height / 2
velocity = 0

text = pygame.font.Font(None, 36)

clock = pygame.time.Clock()

# loop starts
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    shared_data = read_data()

    if shared_data:
        try:
            mass = float(shared_data["mass"])
            acceleration = float(shared_data["acceleration"])
            force = float(shared_data["force"])
        except:
            print("this number does not work")

    velocity = force * 0.05

    
    if velocity < 14 and velocity > -0:
        try:
            x_position += velocity

        except:
            print("Sorry there has been an error, pick a different value")

    else:
        try:
            print("Sorry the values are too high or too low, no animation will run with these values")
       
        except:
            print("Number is good, or there is a glitch")

    if x_position > screen_width:

        try:
            x_position = 0
        
        except:
            print("Sorry there has been a glitch")



    # render 
    screen.fill(white)
    pygame.draw.circle(screen, blue, (int(x_position), y_position), 20)
    mass_text = text.render(f"Mass: {mass}", True, (0, 0, 0))
    accel_text = text.render(f"Acceleration: {acceleration}", True, (0, 0, 0))
    force_text = text.render(f"Force: {force}", True, (0, 0, 0))

    # position of text
    screen.blit(mass_text, (10, 10))
    screen.blit(accel_text, (10, 50))
    screen.blit(force_text, (10, 90))

    pygame.display.flip()

    clock.tick(144)

pygame.quit()
