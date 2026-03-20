"""
Mouse Jiggler - Keep your screen awake by moving mouse in circles
Runs silently, press Ctrl+C in terminal to stop, or kill from Task Manager
"""
import ctypes
import math
import time

# Windows API setup
try:
    SetCursorPos = ctypes.windll.user32.SetCursorPos
    GetCursorPos = ctypes.windll.user32.GetCursorPos
except Exception:
    print("Windows required")
    import sys
    sys.exit(1)


class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]


def get_pos():
    """Get current mouse position."""
    pt = POINT()
    GetCursorPos(ctypes.byref(pt))
    return pt.x, pt.y


def move_to(x, y):
    """Move mouse to position."""
    SetCursorPos(int(x), int(y))


def do_circle(radius=50):
    """Move mouse in small circle."""
    start_x, start_y = get_pos()
    steps = 20
    delay = 0.05

    for i in range(steps + 1):
        angle = (2 * math.pi * i) / steps
        x = start_x + radius * math.cos(angle)
        y = start_y + radius * math.sin(angle)
        move_to(x, y)
        time.sleep(delay)

    # Return to start
    move_to(start_x, start_y)


def main():
    """Main loop."""
    while True:
        do_circle()
        time.sleep(10)


if __name__ == "__main__":
    main()
