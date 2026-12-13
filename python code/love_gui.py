import tkinter as tk
from tkinter import messagebox
import threading
import time
import pywhatkit

# ------------------ APP ------------------

root = tk.Tk()
root.title("Love Message Sender ❤️")
root.geometry("500x650")
root.resizable(False, False)
root.configure(bg="#fff0f5")

stop_event = threading.Event()
worker_running = False

# ------------------ FUNCTIONS ------------------

def log_message(text):
    root.after(0, lambda: status_label.config(text=text))

def start_sending():
    global worker_running

    if worker_running:
        return

    phone = phone_entry.get().strip()
    msg = message_box.get("1.0", "end").strip()

    try:
        interval = int(interval_entry.get())
        count = int(count_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers!")
        return

    if not phone or not msg:
        messagebox.showerror("Error", "Enter phone number and message!")
        return

    if interval < 30 or count < 1 or count > 20:
        messagebox.showerror(
            "Error",
            "Delay must be at least 30 seconds and message count 1-20."
        )
        return

    confirm = messagebox.askyesno(
        "Confirmation",
        f"Send {count} messages to {phone}?\n"
        "Only send to someone who agrees to receive them."
    )

    if not confirm:
        return

    stop_event.clear()
    worker_running = True

    start_button.config(state="disabled")
    status_label.config(text="Starting... ❤️")

    threading.Thread(
        target=send_messages,
        args=(phone, msg, interval, count),
        daemon=True
    ).start()


def send_messages(phone, msg, interval, count):
    global worker_running

    try:
        for i in range(count):

            if stop_event.is_set():
                break

            log_message(f"Preparing message {i + 1}/{count}...")

            pywhatkit.sendwhatmsg_instantly(
                phone,
                msg,
                wait_time=15,
                tab_close=True
            )

            log_message(f"Attempt {i + 1}/{count} completed ❤️")

            if i < count - 1:
                for _ in range(interval):
                    if stop_event.is_set():
                        break
                    time.sleep(1)

        if stop_event.is_set():
            log_message("Stopped ❤️")
        else:
            log_message("Finished ❤️")

    except Exception as e:
        log_message(f"Error: {e}")

    finally:
        worker_running = False
        root.after(0, lambda: start_button.config(state="normal"))


def stop_sending():
    stop_event.set()
    status_label.config(text="Stopping...")

# ------------------ UI ------------------

title_label = tk.Label(
    root,
    text="Love Message Sender ❤️",
    font=("Arial", 22, "bold"),
    bg="#fff0f5",
    fg="#e91e63"
)
title_label.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Send a heartfelt message 💌",
    font=("Arial", 11),
    bg="#fff0f5",
    fg="#555555"
)
subtitle.pack(pady=5)

# Phone
tk.Label(
    root, text="WhatsApp Number (+Country Code)",
    bg="#fff0f5", fg="#333333"
).pack(pady=(15, 5))

phone_entry = tk.Entry(
    root, width=35, font=("Arial", 12)
)
phone_entry.pack(pady=5)

# Message
tk.Label(
    root, text="Your Love Message ❤️",
    bg="#fff0f5", fg="#333333"
).pack(pady=(15, 5))

message_box = tk.Text(
    root, width=40, height=5,
    font=("Arial", 12), wrap="word"
)
message_box.pack(pady=5)

message_box.insert(
    "1.0",
    "I Am Sorry ❤️"
)

# Interval
tk.Label(
    root, text="Delay (seconds, minimum 30)",
    bg="#fff0f5", fg="#333333"
).pack(pady=(15, 5))

interval_entry = tk.Entry(
    root, width=15, font=("Arial", 12)
)
interval_entry.pack(pady=5)
interval_entry.insert(0, "60")

# Count
tk.Label(
    root, text="Number of Messages (1-20)",
    bg="#fff0f5", fg="#333333"
).pack(pady=(15, 5))

count_entry = tk.Entry(
    root, width=15, font=("Arial", 12)
)
count_entry.pack(pady=5)
count_entry.insert(0, "3")

# Buttons
start_button = tk.Button(
    root,
    text="Start Sending ❤️",
    font=("Arial", 13, "bold"),
    bg="#e91e63",
    fg="white",
    width=20,
    command=start_sending
)
start_button.pack(pady=20)

stop_button = tk.Button(
    root,
    text="Stop 🛑",
    font=("Arial", 12, "bold"),
    bg="#555555",
    fg="white",
    width=15,
    command=stop_sending
)
stop_button.pack(pady=5)

# Status
status_label = tk.Label(
    root,
    text="Ready ❤️",
    font=("Arial", 12, "bold"),
    bg="#fff0f5",
    fg="#e91e63",
    wraplength=420
)
status_label.pack(pady=20)

footer = tk.Label(
    root,
    text="Made with Python ❤️",
    font=("Arial", 10),
    bg="#fff0f5",
    fg="#888888"
)
footer.pack(side="bottom", pady=15)

# ------------------ RUN ------------------

root.mainloop()