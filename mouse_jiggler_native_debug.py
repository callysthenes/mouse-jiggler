import ctypes
import math
import time
import sys


def move_mouse(x, y):
    """Move mouse to screen coordinates using native Windows API."""
    result = ctypes.windll.user32.SetCursorPos(int(x), int(y))
    return result


def get_mouse_pos():
    """Get current mouse position using native Windows API."""
    class POINT(ctypes.Structure):
        _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

    point = POINT()
    ctypes.windll.user32.GetCursorPos(ctypes.byref(point))
    return point.x, point.y


def move_in_circle(radius=50, duration=1.0):
    """Move mouse in a circle and return to starting position."""
    print("Starting circle movement...")
    start_x, start_y = get_mouse_pos()
    print(f"Start position: {start_x}, {start_y}")

    points = 30
    step_time = duration / points

    for i in range(points + 1):
        angle = (2 * math.pi * i) / points
        x = start_x + radius * math.cos(angle)
        y = start_y + radius * math.sin(angle)
        move_mouse(x, y)
        time.sleep(step_time)

    move_mouse(start_x, start_y)
    print("Circle completed!")


if __name__ == "__main__":
    print("Mouse Jiggler Starting...")
    print("Press Ctrl+C to stop")

    try:
        while True:
            move_in_circle()
            print(f"Waiting 10 seconds... ({time.strftime('%H:%M:%S')})")
            time.sleep(10)
    except KeyboardInterrupt:
        print("\nStopped!")
    except Exception as e:
        print(f"Error: {e}")
        input("Press Enter to exit...")
