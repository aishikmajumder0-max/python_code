import time

i = 1

try:
    while True:
        print(f"{i}. I Am Sorry ")
        i += 1 
        time.sleep(0.1)

except KeyboardInterrupt:
    print("\nLoop stopped. ")