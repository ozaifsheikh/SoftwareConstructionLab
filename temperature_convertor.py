import tkinter as tk
from tkinter import messagebox


# Function to convert Celsius into Fahrenheit
def convert_temperature():

    celsius = temperature_entry.get().strip()

    # Check whether input is empty
    if not celsius:
        messagebox.showwarning(
            "Input Error",
            "Please enter a temperature."
        )
        return

    # Validate numeric input
    try:
        celsius = float(celsius)

        # Apply conversion formula
        fahrenheit = (celsius * 9 / 5) + 32

        # Display result
        result_label.config(
            text=f"Temperature: {fahrenheit:.2f} °F"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid numeric temperature."
        )


# Create main window
root = tk.Tk()

root.title("Temperature Converter")
root.geometry("400x300")
root.resizable(False, False)


# Heading
heading = tk.Label(
    root,
    text="Celsius to Fahrenheit Converter",
    font=("Arial", 14, "bold")
)
heading.pack(pady=20)


# Input label
tk.Label(
    root,
    text="Enter Temperature in Celsius:"
).pack(pady=5)


# Temperature input field
temperature_entry = tk.Entry(root, width=25)
temperature_entry.pack(pady=5)


# Convert button
convert_button = tk.Button(
    root,
    text="Convert",
    command=convert_temperature
)
convert_button.pack(pady=15)


# Result label
result_label = tk.Label(
    root,
    text="Result will appear here",
    font=("Arial", 12)
)
result_label.pack(pady=10)


# Start application
root.mainloop()