import tkinter as tk
import os
import subprocess as sub

def open_home_page():
    global home_page
    home_page = os.path.join(os.path.dirname(__file__), "New_Welcome_Page.py")
    sub.Popen(["python", home_page],)
    print(f"Attempting to open: {home_page}")

def goback():
    root.withdraw()
    open_home_page()

#the root is the main window of the app!
root = tk.Tk()
root.title("Newton's First Law")

#This sets window properties
root.configure(background= "sky blue")
root.minsize(250,230)
root.maxsize(600, 500)
root.geometry("390x340+550+290")

def open_Newton_1():
    global Newton_1
    Newton_1 = os.path.join(os.path.dirname(__file__), "FirstLawAnimation.py")
    sub.Popen(["python", Newton_1],)
    print(f"Attempting to open: {Newton_1}")
    root.withdraw()

#This adds label for writting information about Law
First_Explanation = tk.Label(root, text="Newton's first law of inertia states that all objects will stay at rest or in constant motion unless a force outside of that object changes its state."
,foreground="black", background="sky blue", wraplength = "350")
First_Explanation.pack()

#This displays an image and changes its size
newton_image1 = tk.PhotoImage(file="C:/Users/aidan/Documents/Python/Evaluation/First_Law_1.png")
newton_image1 = newton_image1.zoom(1)
newton_image1 = newton_image1.subsample(3)
tk.Label(root, image=newton_image1).pack(pady=3)

#This adds label for writting information about Law
First_Explanation_2 = tk.Label(root, text="We can look at a football to visualise this concept. A ball is completely still, until a player adds a force to it, sending it flying into the goal. Sadly, it was an off-side goal. The net stops the ball because it creates a force against the ball's movement. \n Now let's learn it better with an animation.\n", foreground="black", background="sky blue", wraplength = "350")
First_Explanation_2.pack()

#Creates and places a continue button
continue_button = tk.Button(root, text="Next", command=open_Newton_1, pady=-1)
continue_button.pack()

#Creates and places a continue button
return_button = tk.Button(root, text="Back", command=goback, pady=-1)
return_button.pack()

#Starts the pages main event loop
root.mainloop()