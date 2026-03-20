import ctypes
import time

print("Mouse Test - Moving mouse in a square pattern")
print("Watch your mouse cursor!")
print("Starting in 3 seconds...")
time.sleep(3)

# Move in a square pattern
print("Moving top-left...")
ctypes.windll.user32.SetCursorPos(100, 100)
time.sleep(1)

print("Moving top-right...")
ctypes.windll.user32.SetCursorPos(300, 100)
time.sleep(1)

print("Moving bottom-right...")
ctypes.windll.user32.SetCursorPos(300, 300)
time.sleep(1)

print("Moving bottom-left...")
ctypes.windll.user32.SetCursorPos(100, 300)
time.sleep(1)

print("Moving center...")
ctypes.windll.user32.SetCursorPos(200, 200)

print("\nTest complete! If you saw the mouse move, it's working!")
input("Press Enter to exit...")
