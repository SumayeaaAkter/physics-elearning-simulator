import tkinter as tk
from tkinter import messagebox
import subprocess as sub
import pygame
import os

def open_home_page():
    global home_page
    home_page = os.path.join(os.path.dirname(__file__), "New_Welcome_Page.py")
    sub.Popen(["python", home_page],)
    print(f"Attempting to open: {home_page}")

# Function to create the file if it doesn't exist
def create_user_file():
    if not os.path.exists("Usernames_and_passwords.txt"):
        with open("Usernames_and_passwords.txt", "w") as file:
            # Create the file if it doesn't exist (empty for now)
            file.write("")

# Call the function to ensure the file exists before any operation
create_user_file()

# Shows message telling to create an account or login
messagebox.showinfo("Warning about needing to make an account", "Please Login or Create an account")

# Function to disable music and make the button disappear and reappear
def music_disable():
    pygame.mixer.music.pause()
    if disable_music.winfo_viewable():
        disable_music.pack_forget()
    if not enable_music.winfo_viewable():
        enable_music.pack()

# Function to enable music again
def music_enable():
    pygame.mixer.music.unpause()
    if enable_music.winfo_viewable():
        enable_music.pack_forget()
    if not disable_music.winfo_viewable():
        disable_music.pack()

# Function that validates the login
def validate_enter():
    global home_page
    user_id = username_entry.get()
    password = password_entry.get()

    if user_id == username_entry.get() and user_id != "" and password == password_entry.get() and password != "":
        messagebox.showinfo("Successful Login", f"Hello {user_id.capitalize()}, welcome to Learning with Newton!")
        root.withdraw()
        open_home_page()
    else:
        messagebox.showerror("Unsuccessful Login", "Invalid username or password")

# The root is the main window of the app!
root = tk.Tk()
root.title("Learning with Newton")

# This sets window properties
root.configure(background="sky blue")
root.minsize(250, 230)
root.maxsize(600, 500)
root.geometry("390x340+550+290")

# This displays an image and changes its size
newton_image1 = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "Isaac_Newton_1.png"))
newton_image1 = newton_image1.zoom(2)
newton_image1 = newton_image1.subsample(28)
tk.Label(root, image=newton_image1).pack(pady=3)

# This adds username label and entry
username_label = tk.Label(root, text="User ID:", background="sky blue")
username_label.pack()

username_entry = tk.Entry(root)
username_entry.pack()

# This adds password label and entry
password_label = tk.Label(root, text="Password:", background="sky blue")
password_label.pack()

password_entry = tk.Entry(root, show="*")  # shows asterisks for/instead of the password
password_entry.pack()

# Creates a remember me checkbox
remember_me_variable = tk.IntVar()
remember_me_check = tk.Checkbutton(root, text="Remember Me", background="sky blue", variable=remember_me_variable)
remember_me_check.pack(pady=3)

# Creates and places a login button
enter_button = tk.Button(root, text="Enter", command=validate_enter)
enter_button.pack()

# Function for changing tab
def next_page():
    # Deletes everything in the original page to give space to the new one
    root.withdraw()

    # Allows a new screen to be made, supposedly
    w = tk.Toplevel(root)

    # Function that validates the creation of an account
    def validate_creation():
        user_id = username_entry.get()
        password = password_entry.get()
        confirm = confirm_password_entry.get()

        # Open the file in read mode to check existing usernames
        with open("Usernames_and_passwords.txt", "r") as usernames_passwords:
            # Read all lines and check if username already exists
            existing_users = usernames_passwords.readlines()
            usernames_passwords_dict = dict(line.strip().split(':') for line in existing_users if ':' in line)

        # Here is where we add validation logic
        if user_id == username_entry.get() and user_id not in usernames_passwords_dict and user_id != "" and password == password_entry.get() and password != "" and confirm == confirm_password_entry.get() and confirm == password:
            messagebox.showinfo("Account Successfully Created", f"Hello {user_id.capitalize()}, welcome to Learning with Newton!")

            # Allows usernames and confirmed passwords to be saved in a file
            with open("Usernames_and_passwords.txt", "a") as usernames_passwords:
                usernames_passwords.write(f"{user_id}:{password}\n")

            # Add the "Back to Login" button after account creation
            back_button = tk.Button(w, text="Back to Login", command=lambda: back_to_login(w))
            back_button.pack(pady=5)

        elif confirm != password:
            messagebox.showerror("Password Cannot be Confirmed", "Password does not match its confirmation")

        else:
            messagebox.showerror("Account Creation Unsuccessful", "Invalid username or password")

    # Configure things in the new toplevel screen
    w.configure(background="sky blue")
    w.minsize(250, 230)
    w.maxsize(600, 500)
    w.geometry("390x340+550+290")

    # This adds username label and entry
    username_label = tk.Label(w, text="User ID:", background="sky blue")
    username_label.pack()

    username_entry = tk.Entry(w)
    username_entry.pack()

    # This adds password label and entry
    password_label = tk.Label(w, text="Password:", background="sky blue")
    password_label.pack()

    password_entry = tk.Entry(w, show="*")  # shows asterisks for/instead of the password
    password_entry.pack()

    # This adds confirm password section
    confirm_label = tk.Label(w, text="Confirm Password:", background="sky blue")
    confirm_label.pack()

    confirm_password_entry = tk.Entry(w, show="*")  # shows asterisks for/instead of the password
    confirm_password_entry.pack()

    # Creates a remember me checkbox for the create account page
    remember_me_check_c = tk.Checkbutton(w, text="Remember Me", background="sky blue", variable=remember_me_variable)
    remember_me_check_c.pack(pady=3)

    # Creates and places a create account button
    true_create_button = tk.Button(w, text="Create Account", command=validate_creation)
    true_create_button.pack(pady=5)

    # Recreates the disable music button
    disable_music = tk.Button(w, text="Disable Music", command=music_disable)
    disable_music.pack()

    # Creates the enable music button and makes it not start showing
    enable_music = tk.Button(w, text="Enable Music", command=music_enable)
    enable_music.pack()
    enable_music.pack_forget()

# Creates and places a create account button that sends user to the create account page
New_account_button = tk.Button(root, text="New Account", command=next_page)
New_account_button.pack(pady=5)

# Adds music
pygame.mixer.init()
pygame.mixer.music.load(os.path.join(os.path.dirname(__file__), "01_Bach_Partita_No. 3_violin_1.mp3"))
pygame.mixer.music.play()
pygame.time.wait(1)
pygame.mixer.music.rewind()

# Creates the disable music button
disable_music = tk.Button(root, text="Disable Music", command=music_disable)
disable_music.pack()

# Creates the enable music button and makes it not start showing
enable_music = tk.Button(root, text="Enable Music", command=music_enable)
enable_music.pack()
enable_music.pack_forget()

# Function to switch back to the login page
def back_to_login(w):
    w.destroy() 
    root.deiconify()  


# Starts the pages main event loop
root.mainloop()
