import pyautogui
import time
import pyperclip

# Toggle this variable: True for file, False for clipboard
use_file = False

# Path to the text file
file_path = r"---ENTER_PATH_HERE---"

def get_content():
    if use_file:
        try:
            with open(file_path, 'r') as file:
                return file.readlines()
        except FileNotFoundError:
            print(f"Error: The file '{file_path}' does not exist.")
            return None
    else:
        # Get text from clipboard and split into lines
        clipboard_content = pyperclip.paste()
        if not clipboard_content:
            print("Clipboard is empty.")
            return None
        return clipboard_content.splitlines()

# Execution
content = get_content()

if content:
    print(f"Mode: {'File' if use_file else 'Clipboard'}")
    print("You have 10 seconds to place your cursor in the desired input field...")
    time.sleep(10)

    for line in content:
        # .strip() removes trailing newlines/spaces
        pyautogui.typewrite(line.strip(), interval=0.1)
        pyautogui.press('enter')
        time.sleep(0.5)

    print("Done typing!")