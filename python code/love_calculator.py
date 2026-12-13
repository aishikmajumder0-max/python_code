import tkinter as tk
import random
import hashlib

# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("Love Calculator ❤️")
root.geometry("730x500")
root.resizable(False, False)
root.configure(bg="#ff00a8")

# ---------------- CANVAS ----------------

canvas = tk.Canvas(
    root,
    width=730,
    height=500,
    bg="#ff00a8",
    highlightthickness=0
)
canvas.pack()

canvas.create_text(
    365, 35,
    text="Love Calculator",
    font=("Georgia", 26, "bold"),
    fill="#f8d9e8"
)

# Card
canvas.create_rectangle(
    48, 75, 680, 465,
    fill="#d92a91",
    outline="#d92a91"
)

canvas.create_text(
    510, 120,
    text="Love Calculator ❤️",
    font=("Georgia", 18, "bold", "italic"),
    fill="#f8d9e8"
)

# ---------------- HEART ----------------

def draw_heart(canvas, center_x, center_y, size, color):
    import math

    points = []

    for i in range(360):
        t = i * math.pi / 180

        x = 16 * (math.sin(t) ** 3)
        y = -(13 * math.cos(t)
              - 5 * math.cos(2 * t)
              - 2 * math.cos(3 * t)
              - math.cos(4 * t))

        points.extend([
            center_x + x * size / 32,
            center_y + y * size / 32
        ])

    canvas.create_polygon(
        points,
        fill=color,
        outline=color,
        smooth=True
    )


draw_heart(canvas, 500, 270, 280, "#ff00b7")

heart_text = canvas.create_text(
    500, 270,
    text="?",
    font=("Georgia", 65, "bold"),
    fill="#f7d9e8"
)

# ---------------- INPUTS ----------------

canvas.create_text(
    88, 140,
    text="Your Name",
    anchor="w",
    font=("Georgia", 14),
    fill="#f8d9e8"
)

name1 = tk.Entry(
    root,
    font=("Georgia", 14),
    justify="center",
    bg="#b92382",
    fg="white",
    insertbackground="white",
    relief="flat"
)

canvas.create_window(
    213, 185,
    window=name1,
    width=270,
    height=55
)

canvas.create_text(
    88, 245,
    text="Your Lover's Name",
    anchor="w",
    font=("Georgia", 14),
    fill="#f8d9e8"
)

name2 = tk.Entry(
    root,
    font=("Georgia", 14),
    justify="center",
    bg="#b92382",
    fg="white",
    insertbackground="white",
    relief="flat"
)

canvas.create_window(
    213, 290,
    window=name2,
    width=270,
    height=55
)

# ---------------- CALCULATE ----------------

def calculate_love():
    first = name1.get().strip()
    second = name2.get().strip()

    if not first or not second:
        result_label.config(text="Please enter both names ❤️")
        return

    combined = (first.lower() + second.lower()).replace(" ", "")
    digest = hashlib.sha256(combined.encode()).hexdigest()

    score = int(digest[:8], 16) % 101

    canvas.itemconfig(heart_text, text=f"{score}%")

    if score >= 90:
        result = "Perfect Love! ❤️"
    elif score >= 75:
        result = "Beautiful Love! 💕"
    elif score >= 50:
        result = "Sweet Connection! 💗"
    else:
        result = "Keep spreading love! ❤️"

    result_label.config(text=result)


# ---------------- BUTTON ----------------

calculate_button = tk.Button(
    root,
    text="Calculate ❤️",
    font=("Georgia", 14),
    bg="#e44799",
    fg="white",
    activebackground="#ff69b4",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=calculate_love
)

canvas.create_window(
    213, 385,
    window=calculate_button,
    width=270,
    height=50
)

# ---------------- RESULT ----------------

result_label = tk.Label(
    root,
    text="",
    font=("Georgia", 15, "bold"),
    bg="#d92a91",
    fg="#ffe4ef"
)

canvas.create_window(
    500, 390,
    window=result_label,
    width=260
)

# ---------------- RUN ----------------

root.mainloop()