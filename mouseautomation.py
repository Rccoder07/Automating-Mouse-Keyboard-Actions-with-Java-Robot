import pyautogui
import time

# Wait before automation starts
print("Automation will start in 5 seconds...")
time.sleep(5)

# Get screen resolution
screen_width, screen_height = pyautogui.size()

print("Screen Resolution:")
print("Width :", screen_width)
print("Height:", screen_height)

# Move mouse to center
center_x = screen_width // 2
center_y = screen_height // 2

pyautogui.moveTo(center_x, center_y, duration=2)

# Click at center
pyautogui.click()

# Small delay
time.sleep(1)

# Close active window using ALT + F4
pyautogui.hotkey('alt', 'f4')

print("Automation Completed")