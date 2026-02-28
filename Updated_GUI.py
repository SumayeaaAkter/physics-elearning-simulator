import tkinter as tk
import subprocess as sub
import json
import os


# Establish variables
force = ''
mass = ''
accel = ''
calc = ''

def open_home_page():
    global home_page
    home_page = os.path.join(os.path.dirname(__file__), "New_Welcome_Page.py")
    sub.Popen(["python", home_page],)
    print(f"Attempting to open: {home_page}")

def goback():
    root.withdraw()
    open_home_page()

def write_data():
        data = {
            "mass": float(mass),
            "acceleration": float(accel),
            "force": float(force)
        }
        with open("shared_data.json", "w") as f:
            json.dump(data, f)


def run_animation():
    global animation
    animation = os.path.join(os.path.dirname(__file__), "Updated_Animation.py")
    sub.Popen(["python", animation],)
    print(f"Attempting to open: {animation}")

# This function multiplies two numbers
def multiply(x, y):
    return x * y

# This function divides two numbers
def divide(x, y):
    return x / y

# Submit function and return of values
def submit():
    global mass, force, accel
    force = force_var.get()
    mass = mass_var.get()
    accel = accel_var.get()
    
    print("The force is: " + str(force)+'N')
    print("The mass is: " + str(mass)+'kg')
    print("The acceleration is: " + str(accel)+'m/s^2')
    
    force_var.set("")
    mass_var.set("")
    accel_var.set("")

# Calculate function for f=ma + return of variables
def calculate():
    submit()
    global mass, force, accel, calc
    try:
        if force == 'x':
            try:
                force = multiply(float(mass), float(accel))
                calc = f"Calculated force is: {force} N"
            except:
                calc = "invalid calculation, cannot multiply by letters or symbols"

        elif mass == 'x':
            try:
                mass = divide(float(force), float(accel))
                calc = f"Calculated mass is: {mass} kg"
            except:
                calc = "Invalid formula, cannot divide by 0, letters or symbols"

        elif accel == 'x':
            try:
                accel = divide(float(force), float(mass))
                calc = f"Calculated acceleration is: {accel} m/s^2"
            except:
                calc = "Invalid formula, cannot divide by 0, letters or symbols"
        
        else:
            calc = "Please enter 'x' for values to be calculated."

    except ValueError:
        calc = "Error: please enter a valid number"
    except Exception:
        calc = "Please enter number values or 'x'"
    
    calc_data.config(text=calc)

    #saves data to shared file
    write_data()

def animate():
        run_animation()
        calculate()


# Window Configuration
root = tk.Tk()
root.title("Force, Mass, and Acceleration Calculator")
root.geometry("400x300")
root.configure(bg='skyblue')

# Establish variables
force_var = tk.StringVar()
mass_var = tk.StringVar()
accel_var = tk.StringVar()
force = tk.StringVar()
mass = tk.StringVar()
accel = tk.StringVar()

# Create labels and entry
force_label = tk.Label(root, text='Force', font=('calibre', 10, 'bold'))
force_entry = tk.Entry(root, textvariable=force_var, font=('calibre', 10, 'normal'))
mass_label = tk.Label(root, text='Mass', font=('calibre', 10, 'bold'))
mass_entry = tk.Entry(root, textvariable=mass_var, font=('calibre', 10, 'normal'))
accel_label = tk.Label(root, text='Accel', font=('calibre', 10, 'bold'))
accel_entry = tk.Entry(root, textvariable=accel_var, font=('calibre', 10, 'normal'))
sub_btn = tk.Button(root, text='Submit', command=submit)
calc_btn = tk.Button(root, text='Calculate', command=calculate)
calc_data = tk.Label(root,foreground = 'black', background = "skyblue" ,text=calc, font=('Times New Roman', 10, 'bold'), wraplength = 120)
run_btn = tk.Button(root, text='run animation', font=('Times New Roman', 10, 'bold'), command=animate)
back_btn = tk.Button(root, text='Go Back', font=('Times New Roman', 10, 'bold'), command=goback)

# Label and entry position on grid
force_label.grid(row=0, column=0, padx=10, pady=10)
force_entry.grid(row=0, column=1, padx=10, pady=10)
mass_label.grid(row=1, column=0, padx=10, pady=10)
mass_entry.grid(row=1, column=1, padx=10, pady=10)
accel_label.grid(row=2, column=0, padx=10, pady=10)
accel_entry.grid(row=2, column=1, padx=10, pady=10)
sub_btn.grid(row=3, column=0, padx=10, pady=10)
calc_btn.grid(row=3, column=1, padx=10, pady=10)
calc_data.grid(row=4, column=1)
run_btn.grid(row=3, column=2, padx=10, pady=10)
back_btn.grid(row=4, column=2, padx=10, pady=10)

root.mainloop()