import tkinter as tk
import math
import random
from pathlib import Path

# Optional music support: install pygame and place a music file named romantic.mp3
# in the same folder as this script.
try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False

WIDTH, HEIGHT = 730, 560
BG = "#ff00a8"
CARD = "#d92a91"
HEART = "#ff1493"

root = tk.Tk()
root.title("Love Calculator ❤️")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)
root.configure(bg=BG)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=BG, highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Floating hearts animation
floating = []
for _ in range(24):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(8, 18)
    speed = random.uniform(0.5, 1.7)
    item = canvas.create_text(x, y, text="♥", font=("Arial", size), fill="#ff8bd5")
    floating.append([item, x, y, size, speed])

# Title
canvas.create_text(WIDTH // 2, 35, text="Love Calculator",
                   font=("Georgia", 26, "bold"), fill="#ffe1ed")

# Card shadow and card
canvas.create_rectangle(52, 88, 682, 478, fill="#b71977", outline="")
canvas.create_rectangle(45, 80, 675, 470, fill=CARD, outline="")

canvas.create_text(505, 125, text="Love is in the air! ❤️",
                   font=("Georgia", 18, "bold", "italic"), fill="#ffe1ed")

# Heart drawing helper
def heart_points(cx, cy, scale):
    points = []
    for i in range(361):
        t = i * math.pi / 180
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2*t)
              - 2 * math.cos(3*t) - math.cos(4*t))
        points.extend([cx + x * scale, cy + y * scale])
    return points

heart_id = canvas.create_polygon(
    heart_points(505, 275, 7.5),
    fill=HEART, outline="#ff70c8", width=2, smooth=True
)
heart_text = canvas.create_text(505, 275, text="?",
                               font=("Georgia", 65, "bold"), fill="#ffe1ed")

# Name entry fields
canvas.create_text(88, 145, text="Your Name", anchor="w",
                  font=("Georgia", 14), fill="#ffe1ed")
name1 = tk.Entry(root, font=("Georgia", 14), justify="center",
                 bg="#b92382", fg="white", insertbackground="white",
                 relief="flat")
canvas.create_window(215, 190, window=name1, width=270, height=52)

canvas.create_text(88, 250, text="Your Lover's Name", anchor="w",
                  font=("Georgia", 14), fill="#ffe1ed")
name2 = tk.Entry(root, font=("Georgia", 14), justify="center",
                 bg="#b92382", fg="white", insertbackground="white",
                 relief="flat")
canvas.create_window(215, 295, window=name2, width=270, height=52)

result_label = tk.Label(root, text="", font=("Georgia", 15, "bold"),
                        bg=CARD, fg="#ffe1ed", wraplength=250)
canvas.create_window(505, 405, window=result_label, width=270)

def calculate():
    first = name1.get().strip()
    second = name2.get().strip()
    if not first or not second:
        result_label.config(text="Please enter both names ❤️")
        return
    # Order-independent, stable playful score (not a real compatibility measure).
    pair = "|".join(sorted([first.lower(), second.lower()]))
    score = int.from_bytes(__import__("hashlib").sha256(pair.encode()).digest()[:4], "big") % 101
    canvas.itemconfig(heart_text, text=f"{score}%")
    if score >= 90:
        text = "Perfect Love! ❤️"
    elif score >= 75:
        text = "Beautiful Love! 💕"
    elif score >= 50:
        text = "Sweet Connection! 💗"
    else:
        text = "Keep spreading love! 💞"
    result_label.config(text=text)

button = tk.Button(root, text="Calculate ❤️", command=calculate,
                   font=("Georgia", 14), bg="#e44799", fg="white",
                   activebackground="#ff69b4", relief="flat", cursor="hand2")
canvas.create_window(215, 390, window=button, width=270, height=50)

# Music controls (optional MP3)
music_file = Path(__file__).with_name("romantic.mp3")
music_on = False

def toggle_music():
    global music_on
    if not PYGAME_AVAILABLE:
        result_label.config(text="Install pygame to enable music")
        return
    if not music_file.exists():
        result_label.config(text="Put romantic.mp3 beside this script")
        return
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        if music_on:
            pygame.mixer.music.pause()
            music_on = False
            music_button.config(text="Play Music 🎵")
        else:
            if not pygame.mixer.music.get_busy():
                pygame.mixer.music.load(str(music_file))
                pygame.mixer.music.play(-1)
            else:
                pygame.mixer.music.unpause()
            music_on = True
            music_button.config(text="Pause Music ⏸")
    except Exception as exc:
        result_label.config(text=f"Music error: {exc}")

music_button = tk.Button(root, text="Play Music 🎵", command=toggle_music,
                         font=("Arial", 11), bg="#ad237a", fg="white",
                         relief="flat", cursor="hand2")
canvas.create_window(505, 445, window=music_button, width=170, height=34)

# Animation loop
def animate():
    for item, x, y, size, speed in floating:
        y -= speed
        if y < -25:
            y = HEIGHT + 25
            x = random.randint(0, WIDTH)
        canvas.coords(item, x, y)
        floating_item = item
        floating_entry = next((f for f in floating if f[0] == floating_item), None)
        if floating_entry:
            floating_entry[1] = x
            floating_entry[2] = y
    # gentle heart pulse
    pulse = 7.3 + 0.25 * math.sin(time_value[0])
    canvas.coords(heart_id, heart_points(505, 275, pulse))
    time_value[0] += 0.09
    root.after(35, animate)

time_value = [0.0]
animate()

def close_app():
    try:
        if PYGAME_AVAILABLE and pygame.mixer.get_init():
            pygame.mixer.music.stop()
            pygame.mixer.quit()
    except Exception:
        pass
    root.destroy()

root.protocol("WM_DELETE_WINDOW", close_app)
root.mainloop()
