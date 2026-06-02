import tkinter as tk

def submit_data():
    # Get data from text fields
    data1 = entry1.get()
    data2 = entry2.get()
    # Display the data (you can modify this part to suit your needs)
    print("Data 1:", data1)
    print("Data 2:", data2)

    # Clear the text fields
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)

# Create the main window
root = tk.Tk()
root.title("Window Wizard")

# Create labels
label1 = tk.Label(root, text="Label 1:")
label2 = tk.Label(root, text="Label 2:")

# Create entry fields
entry1 = tk.Entry(root)
entry2 = tk.Entry(root)

# Create buttons
submit_button = tk.Button(root, text="Submit", command=submit_data)
reset_button = tk.Button(root, text="Reset", command=reset_fields)

# Grid layout - placing labels, entry fields, and buttons
label1.grid(row=0, column=0, padx=5, pady=5)
entry1.grid(row=0, column=1, padx=5, pady=5)
label2.grid(row=1, column=0, padx=5, pady=5)
entry2.grid(row=1, column=1, padx=5, pady=5)
submit_button.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="WE")
reset_button.grid(row=3, column=0, columnspan=2, padx=5, pady=5, sticky="WE")

# Run the main event loop
root.mainloop()
