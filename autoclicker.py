import time
import threading
import random
from pynput.mouse import Controller as MouseController, Button
from pynput.keyboard import Controller as KeyboardController, Listener, KeyCode

print("=========================================")
print("          GENERAL AUTOCLICKER            ")
print("=========================================")
print("Press ENTER to use the default settings, ")
print("or type your own and press ENTER.\n")

# --- 1. Ask for Delay ---
CLICK_DELAY = 1.0
delay_input = input(f"1. Enter click delay in seconds (Default: {CLICK_DELAY}): ")
if delay_input.strip() != "":
    try:
        CLICK_DELAY = float(delay_input)
    except ValueError:
        print(f"   [!] Invalid number. Using default {CLICK_DELAY}")

# --- 2. Ask for Key ---
KEY_TO_PRESS = 'w'
key_input = input(f"2. Enter keyboard key to press (Default: '{KEY_TO_PRESS}'): ")
if key_input.strip() != "":
    KEY_TO_PRESS = key_input.strip()

# --- 3. Ask for Random Variance (Jitter) ---
JITTER_AMOUNT = 0.1
jitter_input = input(f"3. Enter random variance in seconds (Default: {JITTER_AMOUNT}): ")
if jitter_input.strip() != "":
    try:
        JITTER_AMOUNT = float(jitter_input)
    except ValueError:
        print(f"   [!] Invalid number. Using default {JITTER_AMOUNT}")

# --- Hardcoded Hotkeys ---
START_STOP_KEY = KeyCode(char='[')
EXIT_KEY = KeyCode(char=']')
MOUSE_BUTTON = Button.left

print("\n[+] Setup Complete!\n")

# ==========================================
# AUTOCLICKER LOGIC
# ==========================================

mouse = MouseController()
keyboard = KeyboardController()

class AutoClicker(threading.Thread):
    def __init__(self):
        super(AutoClicker, self).__init__()
        self.delay = CLICK_DELAY
        self.jitter = JITTER_AMOUNT
        self.running = False
        self.program_running = True
        self.daemon = True

    def start_clicking(self):
        self.running = True
        print("[+] Autoclicker STARTED.")

    def stop_clicking(self):
        self.running = False
        print("[-] Autoclicker PAUSED.")

    def exit(self):
        self.stop_clicking()
        self.program_running = False
        print("[!] Exiting program...")

    def run(self):
        while self.program_running:
            while self.running:
                # 1. Perform the mouse click
                mouse.click(MOUSE_BUTTON)
                
                # 2. Perform the keyboard press
                if len(KEY_TO_PRESS) == 1:
                    keyboard.press(KEY_TO_PRESS)
                    keyboard.release(KEY_TO_PRESS)
                
                # 3. Create a randomized delay based on user input
                jitter_val = random.uniform(-self.jitter, self.jitter) 
                random_delay = max(0.1, self.delay + jitter_val)
                
                # 4. Wait before next action (Interruptible Sleep)
                slept_for = 0
                while slept_for < random_delay and self.running:
                    time.sleep(0.1)
                    slept_for += 0.1
                
            # Sleep briefly while paused to prevent high CPU usage
            time.sleep(0.1)

# Initialize the autoclicker thread
click_thread = AutoClicker()
click_thread.start()

def on_press(key):
    # Toggle start/stop
    if key == START_STOP_KEY:
        if click_thread.running:
            click_thread.stop_clicking()
        else:
            click_thread.start_clicking()
            
    # Exit the program entirely
    elif key == EXIT_KEY:
        click_thread.exit()
        listener.stop()

print("--- Autoclicker Ready ---")
print(f"Start/Pause: Press '{START_STOP_KEY.char}'")
print(f"Exit: Press '{EXIT_KEY.char}'")
print(f"Current Action: Left Click + Press '{KEY_TO_PRESS}' every {CLICK_DELAY}s (± {JITTER_AMOUNT}s).")

# Start listening for the hotkeys
with Listener(on_press=on_press) as listener:
    listener.join()
