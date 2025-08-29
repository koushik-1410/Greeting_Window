import tkinter as tk
from datetime import datetime

# customize msg
hour = datetime.now().hour
if 5 <= hour < 12:
    greeting = "Good Morning"
elif 12 <= hour < 18:
    greeting = "Good Afternoon"
else:
    greeting = "Good Evening"

root = tk.Tk()
root.title("Greeting")
root.geometry("400x200")  

# Set background color
root.configure(bg="#2C3E50")   

# window is always on top
root.attributes("-topmost", True)

# font & color
msg = tk.Label(
    root,
    text=f"Hlw Owner!\n🌸{greeting}🌸\n🙏Radhe Radhe🙏",
    font=("Segoe Script", 16, "bold"),  
    fg="#ECF0F1",   
    bg="#2C3E50",   
    justify="center"
)
msg.pack(expand=True)

# close after 5 seconds
root.after(5000, root.destroy)

root.mainloop()

