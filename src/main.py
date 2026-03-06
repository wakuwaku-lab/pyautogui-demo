#!/usr/bin/env python3
"""
PyAutoGUI Demo - GUI Automation Examples
"""

import pyautogui
import time
import sys


def get_screen_info():
    """Get and display screen information."""
    width, height = pyautogui.size()
    print(f"Screen size: {width}x{height}")
    return width, height


def demo_mouse_movement():
    """Demonstrate mouse cursor movement."""
    print("\n=== Mouse Movement Demo ===")
    
    print("Moving to (100, 100) instantly...")
    pyautogui.moveTo(100, 100)
    time.sleep(1)
    
    print("Moving to (500, 500) over 2 seconds...")
    pyautogui.moveTo(500, 500, duration=2)
    time.sleep(1)
    
    print("Moving relatively: right 100, down 50...")
    pyautogui.moveRel(100, 50, duration=1)
    print("Mouse movement demo complete!")


def demo_mouse_click():
    """Demonstrate mouse click operations."""
    print("\n=== Mouse Click Demo ===")
    
    print("Left click at current position...")
    pyautogui.click()
    time.sleep(0.5)
    
    print("Click at (300, 400)...")
    pyautogui.click(x=300, y=400)
    time.sleep(0.5)
    
    print("Right click at (500, 600)...")
    pyautogui.click(x=500, y=600, button='right')
    time.sleep(0.5)
    
    print("Double click at current position...")
    pyautogui.doubleClick()
    print("Mouse click demo complete!")


def demo_mouse_drag():
    """Demonstrate mouse drag operations."""
    print("\n=== Mouse Drag Demo ===")
    
    start_x, start_y = pyautogui.position()
    print(f"Start position: ({start_x}, {start_y})")
    
    print("Dragging 200 pixels to the right...")
    pyautogui.dragTo(start_x + 200, start_y, duration=1)
    time.sleep(0.5)
    
    print("Dragging -100 left, 100 down...")
    pyautogui.dragRel(-100, 100, duration=0.5)
    print("Mouse drag demo complete!")


def demo_mouse_scroll():
    """Demonstrate mouse scroll operations."""
    print("\n=== Mouse Scroll Demo ===")
    
    print("Scrolling up 10 clicks...")
    pyautogui.scroll(10)
    time.sleep(0.5)
    
    print("Scrolling down 5 clicks...")
    pyautogui.scroll(-5)
    print("Mouse scroll demo complete!")


def demo_keyboard_write():
    """Demonstrate keyboard text input."""
    print("\n=== Keyboard Write Demo ===")
    print("Note: Requires active text input field")
    print("Simulating text input...")
    
    pyautogui.write('Hello, PyAutoGUI!', interval=0.1)
    time.sleep(0.5)
    
    print("Typing slowly...")
    pyautogui.write('Slow typing test.', interval=0.2)
    print("Keyboard write demo complete!")


def demo_keyboard_press():
    """Demonstrate special key presses."""
    print("\n=== Keyboard Press Demo ===")
    print("Note: Requires active window")
    
    print("Pressing Enter...")
    pyautogui.press('enter')
    time.sleep(0.5)
    
    print("Pressing left arrow...")
    pyautogui.press('left')
    time.sleep(0.5)
    
    print("Pressing backspace...")
    pyautogui.press('backspace')
    time.sleep(0.5)
    
    print("Pressing multiple keys: h, e, l, l, o...")
    pyautogui.press(['h', 'e', 'l', 'l', 'o'])
    print("Keyboard press demo complete!")


def demo_hotkey():
    """Demonstrate hotkey combinations."""
    print("\n=== Hotkey Demo ===")
    print("Note: Requires active window")
    
    print("Simulating Ctrl+A (select all)...")
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.5)
    
    print("Simulating Ctrl+C (copy)...")
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.5)
    
    print("Simulating Ctrl+V (paste)...")
    pyautogui.hotkey('ctrl', 'v')
    print("Hotkey demo complete!")


def demo_screenshot():
    """Demonstrate screenshot functionality."""
    print("\n=== Screenshot Demo ===")
    
    print("Taking full screenshot...")
    screenshot = pyautogui.screenshot()
    print(f"Screenshot type: {type(screenshot)}")
    print(f"Screenshot size: {screenshot.size}")
    
    print("Taking region screenshot (100, 200, 300, 400)...")
    region_screenshot = pyautogui.screenshot(region=(100, 200, 300, 400))
    print(f"Region screenshot size: {region_screenshot.size}")
    print("Screenshot demo complete!")


def demo_pixel_info():
    """Demonstrate pixel color detection."""
    print("\n=== Pixel Info Demo ===")
    
    x, y = pyautogui.position()
    print(f"Current mouse position: ({x}, {y})")
    
    pixel_color = pyautogui.pixel(x, y)
    print(f"Pixel color at ({x}, {y}): {pixel_color}")
    
    matches = pyautogui.pixelMatchesColor(x, y, pixel_color)
    print(f"Color matches: {matches}")
    print("Pixel info demo complete!")


def demo_message_boxes():
    """Demonstrate message box functions."""
    print("\n=== Message Box Demo ===")
    
    print("Showing alert box...")
    pyautogui.alert(text='This is an alert!', title='Alert', button='OK')
    
    print("Showing confirm box...")
    response = pyautogui.confirm(
        text='Do you want to continue?',
        title='Confirm',
        buttons=['Yes', 'No']
    )
    print(f"User responded: {response}")
    
    print("Showing prompt box...")
    user_input = pyautogui.prompt(
        text='Enter your name:',
        title='Input',
        default='Guest'
    )
    print(f"User input: {user_input}")
    
    print("Showing password box...")
    password = pyautogui.password(
        text='Enter password:',
        title='Password',
        mask='*'
    )
    print(f"Password entered: {'*' * len(password) if password else 'None'}")
    print("Message box demo complete!")


def demo_safety_features():
    """Demonstrate safety features."""
    print("\n=== Safety Features Demo ===")
    
    print(f"FAILSAFE enabled: {pyautogui.FAILSAFE}")
    print(f"PAUSE set to: {pyautogui.PAUSE} seconds")
    
    print("Setting PAUSE to 0.5 seconds...")
    original_pause = pyautogui.PAUSE
    pyautogui.PAUSE = 0.5
    
    print("Moving mouse (with pause)...")
    pyautogui.moveTo(200, 200, duration=0.5)
    pyautogui.click()
    
    print("Restoring original PAUSE...")
    pyautogui.PAUSE = original_pause
    
    print("Safety features demo complete!")
    print("NOTE: Move mouse to top-left corner (0,0) to trigger FAILSAFE")


def demo_tween_easing():
    """Demonstrate tween/easing functions for mouse movement."""
    print("\n=== Tween/Easing Demo ===")
    
    tweens = [
        ('linear', pyautogui.linear),
        ('easeInQuad', pyautogui.easeInQuad),
        ('easeOutQuad', pyautogui.easeOutQuad),
        ('easeInOutQuad', pyautogui.easeInOutQuad),
    ]
    
    for name, tween in tweens:
        print(f"Testing {name}...")
        pyautogui.moveTo(100, 100, duration=0.5, tween=tween)
        time.sleep(0.3)
    
    print("Tween/easing demo complete!")


def run_demo(mode='full'):
    """Run the demo based on selected mode."""
    print("=" * 50)
    print("PyAutoGUI Demo Starting...")
    print("=" * 50)
    
    get_screen_info()
    
    if mode == 'full':
        demo_mouse_movement()
        demo_mouse_click()
        demo_mouse_drag()
        demo_mouse_scroll()
        demo_keyboard_write()
        demo_keyboard_press()
        demo_hotkey()
        demo_screenshot()
        demo_pixel_info()
        demo_message_boxes()
        demo_safety_features()
        demo_tween_easing()
    elif mode == 'mouse':
        demo_mouse_movement()
        demo_mouse_click()
    elif mode == 'keyboard':
        demo_keyboard_write()
        demo_keyboard_press()
        demo_hotkey()
    elif mode == 'screen':
        demo_screenshot()
        demo_pixel_info()
    elif mode == 'safety':
        demo_safety_features()
    
    print("\n" + "=" * 50)
    print("PyAutoGUI Demo Complete!")
    print("=" * 50)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'full'
    run_demo(mode)
