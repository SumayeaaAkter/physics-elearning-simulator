from tkinter import *
import subprocess as sub
import os
import pygame

def open_Newton_1():
    global Newton_1
    Newton_1 = os.path.join(os.path.dirname(__file__), "Explanation of FIRST Law.py")
    sub.Popen(["python", Newton_1],)
    print(f"Attempting to open: {Newton_1}")
    home_screen.withdraw()


def open_Newton_2():
    global Newton_2
    Newton_2 = os.path.join(os.path.dirname(__file__), "Explanation_of_Second_Law.py")
    sub.Popen(["python", Newton_2],)
    print(f"Attempting to open: {Newton_2}")
    home_screen.withdraw()


def open_Newton_3():
    global Newton_3
    Newton_3 = os.path.join(os.path.dirname(__file__), "Explation of Third Law.py")
    sub.Popen(["python", Newton_3],)
    print(f"Attempting to open: {Newton_3}")
    home_screen.withdraw()

#Function to disable music and make the button disappear and reappear
def music_disable():
    pygame.mixer.music.pause()
    if disable_music.winfo_viewable():
        disable_music.pack_forget()
    if not enable_music.winfo_viewable():
        enable_music.pack()

#Fuction to enable music again
def music_enable():
    pygame.mixer.music.unpause()
    if enable_music.winfo_viewable():
        enable_music.pack_forget()
    if not disable_music.winfo_viewable():
        disable_music.pack()

home_screen = Tk()
home_screen.title('Newton\'s Laws')

#Writting Welcoming people
welcome_label = Label(home_screen, bg = "lightblue", fg = "Black", text = "Welcome to Learning with Newton, here you can pick which law you would like to learn.\n \n We have the options of choosing between Newton's First, Second or Third Law. Press a button and more information will be told to you about it.", wraplength = 400)
welcome_label.place(x=10, y=0)

## Attributes
newtons_first_button = Button(home_screen, text='''Newton's First Law''', width=25, bg="SteelBlue2",
                              command=open_Newton_1)

newtons_first_button.place(x=100, y=120, relheight=0.2, relwidth=0.5)


newtons_second_button = Button(home_screen, text='''Newton's Second Law''', width=25, bg="SteelBlue2",
                               command=open_Newton_2)


newtons_second_button.place(x=100, y=220, relheight=0.2, relwidth=0.5)


newtons_third_button = Button(home_screen, text='''Newton's Third Law''', width=25, bg="SteelBlue2",
                              command=open_Newton_3)


newtons_third_button.place(x=100, y=320,relheight=0.2, relwidth=0.5)


home_screen.configure(bg='lightblue')


home_screen.geometry("430x430")

#Creates the disable music button
disable_music = Button(home_screen, text="Disable Music", command=music_disable)
disable_music.place()

#Creates the enable music button and makes it not start showing
enable_music = Button(home_screen, text="Enable Music", command=music_enable)
enable_music.place()
enable_music.place_forget()


home_screen.mainloop()