import tkinter as tk
import os
import subprocess as sub    

def open_home_page():
    home_page = os.path.join(os.path.dirname(__file__), "New_Welcome_Page.py")
    sub.Popen(["python", home_page],)
    print(f"Attempting to open: {home_page}")

class CarMove:

    def goback(self):
        open_home_page()  
        self.game.master.destroy()  
    

    def __init__(self, game):
        self.game = game
        self.game.title("Car Animation")

        # Create canvas with background
        self.game = tk.Canvas(self.game, width=800, height=600 ,background='lightblue')
        self.game.pack(fill="both", expand= True)


        # Add title and instructions
        self.game.create_text(400, 30, text="Newton's First Law: Inertia", 
            font=('Arial', 18, 'bold'), fill='black')
        
        self.instruction = self.game.create_text(460, 100, 
            text="Click the car to make it move,Click the car again to stop it,\n"
                 "Notice how it moves until you stop it,an object in motion stays in motion!" ,
                font=('Arial', 18), fill='black')


        # Add a "Back" button
        back_button = tk.Button(self.game, text="Go Back", command=self.goback)
        back_button.place(x=400, y=520, anchor="center")



        # Draw a road
        self.game.create_rectangle(0, 300, 800, 450, fill='gray', outline='gray')
        self.game.create_line(0, 375, 800, 375, fill='white', width=3, dash=(15, 15))


        # Creating the car using diffrent shapes
        self.car_body = self.game.create_rectangle(40, 340, 160, 380, fill="red" , outline="black" ,width=2)
        self.car_top = self.game.create_rectangle(70, 320, 130, 340, fill='yellow', outline='black', width=2)
        self.whel1 = self.game.create_oval(60, 375, 80, 395, fill='black')
        self.whel2 = self.game.create_oval(120, 375, 140, 395, fill='black')


        # Group car parts with tags
        self.car_parts = [self.car_body, self.car_top, self.whel1, self.whel2]
        for i in self.car_parts:
            self.game.itemconfig(i, tags=("car" ,))

        self.car_start_position = 40   # Initial position of the car
        self.speed = 0  # the car is not moving
        self.start_moving = False  # Initially, the car won't moving
        
        
        # Binding click to control car
        self.game.tag_bind("car" , "<Button-1>", self.toggle_movement)
        
        self.start_animate()

    def start_animate(self):
        if self.start_moving:
            # Moving all car parts together
            for i in self.car_parts:
                self.game.move(i, self.speed, 0)
            
            self.car_start_position += self.speed

            # Reset it if goes to off screen
            if self.car_start_position > 800:
                reset_distance = -800  # Move back to starting point (-800)
                for i in self.car_parts:
                    self.game.move(i, reset_distance, 0)
                self.car_start_position = 40
        
        
        self.game.after(30, self.start_animate)

    def toggle_movement(self, event=None):
    # Toggle state between clicks
        if self.start_moving:
            self.start_moving = False  # If the car is moving it will stop it
            self.speed = 0  # it will set the speed to 0 to stop the car
        else:
            self.start_moving = True  # If the car is not moving it will start moving
            self.speed = 5  # Set speed to 5 to start moving the car

# Code to run the tkinter application
if __name__ == "__main__":
    game = tk.Tk()
    app = CarMove(game)
    game.mainloop()
