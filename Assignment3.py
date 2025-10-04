# Program Name: Assignment3.py
# Course: IT3883/Section W02
# Student Name: Quin Costales
# Assignment Number: Lab 3
# Due Date: 10/3/2025
# Resources: Python Tkinter documentation, class lecture notes

import tkinter as tk

# Conversion factor: 1 mpg = 0.425143707 km/l

conversionrate = 0.425143707

def convert(event=None):
    """ convert MPG to KM/L and update """
    mpgvalue = mpgentry.get()
    try:
        mpg = float(mpgvalue)   # convert input to flaot

        kml = mpg * conversionrate
        results.config(text=f"{kml:.4f} km/l")  #4 decimal places

    except ValueError:
        # invalid input clear the result
        results.config(text="")
# Create tkinter window

window = tk.Tk()
window.title("MPG to KM/L Converter")
# Create\place widgets

mpglabel = tk.Label(window, text="Enter MPG:")
mpglabel.pack(pady=5)
mpgentry = tk.Entry(window)
mpgentry.pack(pady=5)
# Bind ntry widget to convert function

mpgentry.bind("<KeyRelease>", convert)
results = tk.Label(window, text="", font=("Arial", 14), fg="blue")
results.pack(pady=10)
# Run GUI loop

window.mainloop()
