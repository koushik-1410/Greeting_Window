import tkinter as tk
from datetime import datetime

# greeting according to the time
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

root.configure(bg="#2C3E50")   

# To make the window on the top
root.attributes("-topmost", True)


msg = tk.Label(
    root,
    text=f"Hlw Owner!\n🌸{greeting}🌸\n🙏Radhe Radhe🙏",
    font=("Segoe Script", 16, "bold"),  
    fg="#ECF0F1",   
    bg="#2C3E50",   
    justify="center"
)
msg.pack(expand=True)

# close after 7 seconds
root.after(7000, root.destroy)

root.mainloop()


