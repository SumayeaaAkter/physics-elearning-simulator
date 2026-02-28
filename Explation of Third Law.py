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

def open_Newton_3():
    global Newton_2
    Newton_2 = os.path.join(os.path.dirname(__file__), "ThirdLawAnimation.py")
    sub.Popen(["python", Newton_2],)
    print(f"Attempting to open: {Newton_2}")
    root.withdraw()

#the root is the main window of the app!
root = tk.Tk()
root.title("Newton's Third Law")

#This sets window properties
root.configure(background= "sky blue")
root.minsize(250,230)
root.maxsize(600, 500)
root.geometry("390x340+550+290")

#This adds label for writting information about Law
Third_Explanation = tk.Label(root, text="Newton's third law argues that every action has an equal but opposite reaction. Forces always come in pairs. ",foreground="black", background="sky blue", wraplength = "350")
Third_Explanation.pack()

#This displays an image and changes its size
Third_image1 = tk.PhotoImage(file="C:/Users/aidan/Documents/Python/submission/Third_Law_3.png")
Third_image1 = Third_image1.zoom(2)
Third_image1 = Third_image1.subsample(4)
tk.Label(root, image=Third_image1).pack(pady=3)

#This adds label for writting information about Law
Third_Explanation_2 = tk.Label(root, text="An example of this law is that if you decide to push against a wall for fun, the wall will also push against you. That's why when you push a wall it doesn't instantly cave in. \n  An interactive animation will help in understanding this law.", foreground="black", background="sky blue", wraplength = "350", pady=7)
Third_Explanation_2.pack()

#Creates and places a continue button
continue_button = tk.Button(root, text="Next", command=open_Newton_3, pady=-1)
continue_button.pack()

#Creates and places a continue button
return_button = tk.Button(root, text="Back", command=goback, pady=-1)
return_button.pack()

#Starts the pages main event loop
root.mainloop()