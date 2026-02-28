import tkinter as tk
import os
import subprocess as sub

def open_home_page():
    global home_page
    home_page = os.path.join(os.path.dirname(__file__), "New_Welcome_Page.py")
    sub.Popen(["python", home_page],)
    print(f"Attempting to open: {home_page}")

class CarCollisionLaw:
    
    def goback(self):
        self.canvas.pack_forget() 
        self.game.destroy()  
        open_home_page()

    def __init__(self, game):
        self.game = game
        self.game.title("Newton's Third Law: Action and Reaction")
        
        # Create canvas with background
        self.canvas = tk.Canvas(self.game, width=800, height=600, background='lightblue')
        self.canvas.pack(fill="both", expand=True)

        # Added title and instructions for user
        self.canvas.create_text(400, 30, text="Newton's Third Law: Action and Reaction", 
            font=('Arial', 18, 'bold'), fill='black')
        
        self.instruction = self.canvas.create_text(400, 80, 
            text="Click a car to make it move , Click again to stop it.\n"
                 "When they collide, they'll push each other with Force.",
            font=('Arial', 16), fill='black', anchor="cente")
        
       # Added a "Back" button
        back_button = tk.Button(self.game, text="Go Back", command=self.goback)
        back_button.place(x=400, y=550, anchor="center")


        # Drawing of a road
        self.canvas.create_rectangle(0, 300, 800, 450, fill='gray', outline='gray')
        self.canvas.create_line(0, 375, 800, 375, fill='yellow', width=3, dash=(15, 15))

        # Create Car 1 (Red car with yellow top)
        self.car1_body = self.canvas.create_rectangle(100, 340, 220, 380, fill="red", outline="black", width=2)
        self.car1_top = self.canvas.create_rectangle(130, 320, 190, 340, fill='yellow', outline='black', width=2)
        self.car1_wheel1 = self.canvas.create_oval(120, 375, 140, 395, fill='black')
        self.car1_wheel2 = self.canvas.create_oval(180, 375, 200, 395, fill='black')

        # Create Car 2 (Blue car with cyan top)
        self.car2_body = self.canvas.create_rectangle(500, 340, 620, 380, fill="blue", outline="black", width=2)
        self.car2_top = self.canvas.create_rectangle(530, 320, 590, 340, fill='cyan', outline='black', width=2)
        self.car2_wheel1 = self.canvas.create_oval(520, 375, 540, 395, fill='black')
        self.car2_wheel2 = self.canvas.create_oval(580, 375, 600, 395, fill='black')

        # Group car parts with tags
        self.car1_parts = [self.car1_body, self.car1_top, self.car1_wheel1, self.car1_wheel2]
        self.car2_parts = [self.car2_body, self.car2_top, self.car2_wheel1, self.car2_wheel2]

        for i in self.car1_parts:
            self.canvas.itemconfig(i, tags=("car1", "car"))

        for i in self.car2_parts:
            self.canvas.itemconfig(i, tags=("car2", "car"))

        # Movement variables for Car 1
        self.car1_start_position = 100
        self.car1_speed = 0
        self.car1_moving = False

        # Movement variables for Car 2
        self.car2_start_position = 700
        self.car2_speed = 0
        self.car2_moving = False

        # Bind click events to each car
        self.canvas.tag_bind("car1", "<Button-1>", lambda e: self.toggle_movement(1))
        self.canvas.tag_bind("car2", "<Button-1>", lambda e: self.toggle_movement(2))

        # Start animation loop
        self.animate()

    def toggle_movement(self, car_num):
        # Move Car 1 (moves right)
        if car_num == 1:
            self.car1_moving = not self.car1_moving
            self.car1_speed = 5 if self.car1_moving else 0

        # Move Car 2 (moves left)
        else:
            self.car2_moving = not self.car2_moving
            self.car2_speed = -5 if self.car2_moving else 0  # Moves left
        print(f"Car {car_num} toggled_Moving: {self.car1_moving if car_num == 1 else self.car2_moving}") 
    
    def animate(self):
        # Move Car 1
        if self.car1_moving or abs(self.car1_speed) > 0:
            for i in self.car1_parts:
                self.canvas.move(i, self.car1_speed, 0)
        
        # Move Car 2
        if self.car2_moving or abs(self.car2_speed) > 0:
            for i in self.car2_parts:
                self.canvas.move(i, self.car2_speed, 0)

        # Get current position
        car1_coords = self.canvas.coords(self.car1_body)
        car2_coords = self.canvas.coords(self.car2_body)


        # Checking for collision
        if self.AfterCollision(car1_coords, car2_coords):
            # Reverse the speed to make them go in opposite directions
            self.car1_speed = -self.car1_speed
            self.car2_speed = -self.car2_speed
            self.car1_moving = True
            self.car2_moving = True

        # Check boundaries for both cars
        self.check_edge(car1_coords, self.car1_parts, 1)
        self.check_edge(car2_coords, self.car2_parts, 2)

        # Continue the animation
        self.game.after(30, self.animate)



    def AfterCollision(self, car1_coords, car2_coords):
        #Check if two cars are colliding comparing to bound boxes
        return not (car1_coords[2] < car2_coords[0] or  # car1 right < car2 left
                    car1_coords[3] < car2_coords[1] or  # car1 bottom < car2 top
                    car1_coords[0] > car2_coords[2] or  # car1 left > car2 right
                    car1_coords[1] > car2_coords[3])    # car1 top > car2 bottom

    def check_edge(self, car_coords, car_parts, car_num):
        #when car is out of bounds and reverse direction is needed
        if car_coords[0] <= 0:   # Left boundary check
            move_position = -car_coords[0]
            for i in car_parts:
                self.canvas.move(i, move_position, 0)

            # Reverse speed
            if car_num == 1:
                self.car1_speed = -self.car1_speed
            else:
                self.car2_speed = -self.car2_speed
        
        
        elif car_coords[2] >= 800:    # Right boundary check
            move_position = 800 - car_coords[2]
            for i in car_parts:
                self.canvas.move(i, move_position, 0)

            # Reverse speed
            if car_num == 1:
                self.car1_speed = -self.car1_speed
            else:
                self.car2_speed = -self.car2_speed

if __name__ == "__main__":
    game = tk.Tk()
    app = CarCollisionLaw(game)
    game.mainloop()