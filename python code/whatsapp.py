import pywhatkit
import time

phone = input("Enter WhatsApp number (with country code): ")
message = input("Enter your message: ")

interval = int(input("Delay between messages (seconds): "))
total_messages = int(input("How many messages to send: "))

print("\nStarting WhatsApp Auto Message...")

for i in range(total_messages):
    try:
        pywhatkit.sendwhatmsg_instantly(
            phone,
            message,
            wait_time=15,
            tab_close=True
        )

        print(f"Message {i + 1}/{total_messages} sent!")

        if i < total_messages - 1:
            time.sleep(interval)

    except Exception as e:
        print("Error:", e)
        break

print("Automation finished.")