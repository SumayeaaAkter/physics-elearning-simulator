import tkinter as tk
import os
import subprocess as sub

#the root is the main window of the app!
root = tk.Tk()
root.title("Newton's Second Law")

#This sets window properties
root.configure(background= "sky blue")
root.minsize(250,230)
root.maxsize(600, 500)
root.geometry("390x340+550+290")

#Function that validates the command to go to next page
#If you could add this function, whoever you are, I'd appretiate it

def open_home_page():
    global home_page
    home_page = os.path.join(os.path.dirname(__file__), "New_Welcome_Page.py")
    sub.Popen(["python", home_page],)
    print(f"Attempting to open: {home_page}")

def goback():
    root.withdraw()
    open_home_page()

def open_Newton_2():
    global Newton_2
    Newton_2 = os.path.join(os.path.dirname(__file__), "Updated_GUI.py")
    sub.Popen(["python", Newton_2],)
    print(f"Attempting to open: {Newton_2}")
    root.withdraw()

#This displays formula image and changes its size
Formula = tk.PhotoImage(file="C:/Users/aidan/Documents/Python/submission/Second_Law_2.png")
Formula = Formula.zoom(3)
Formula = Formula.subsample(6)
tk.Label(root, image=Formula).pack(pady=3)

#This adds label for writting information about Law
Second_Explanation = tk.Label(root, text="Newton's second law of motion states that the force (F) acting on an object is equal to its mass (m) times its acceleration (a). As shown below, the more massive something is or the more it accelerates, the higher the force on it must be (don't attempt to roll 500kg balls at home, leave that for the gym)",foreground="black", background="sky blue", wraplength = "350")
Second_Explanation.pack()

#This displays an image and changes its size
Second_Demonstration = tk.PhotoImage(file="C:/Users/aidan/Documents/Python/submission/Second_Law_Formula.png")
Second_Demonstration  = Second_Demonstration.zoom(4)
Second_Demonstration  = Second_Demonstration.subsample(12)
tk.Label(root, image=Second_Demonstration).pack(pady=3)

#This adds label for writting information about Law
Second_Explanation_2 = tk.Label(root, text="Now, let's see an animation about this.", foreground="black", background="sky blue", wraplength = "350", pady=5)
Second_Explanation_2.pack()

#Creates and places a continue button
continue_button = tk.Button(root, text="Next", command=open_Newton_2, pady=-1)
continue_button.pack()

#Creates and places a continue button
return_button = tk.Button(root, text="Back", command=goback, pady=-1)
return_button.pack()

#Starts the pages main event loop
root.mainloop()