import vgamepad as vg
import keyboard
import mouse
import pyautogui
import time

# Disable PyAutoGUI’s failsafe (important!)
pyautogui.FAILSAFE = False

# Get screen size
width, height = pyautogui.size()

# Calculate center position
center_x, center_y = width // 2, height // 2

# Define how close to the edge triggers recentering
EDGE_THRESHOLD = 10  # pixels

gamepad = vg.VX360Gamepad()

prev_mouse_x, prev_mouse_y = mouse.get_position()

mouse_sensitivity = 4000
CENTRE = 0



def update_dpad():
    up    = keyboard.is_pressed('up')
    down  = keyboard.is_pressed('down')
    left  = keyboard.is_pressed('left')
    right = keyboard.is_pressed('right')

    # First release all D‑pad directions
    gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
    gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
    gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
    gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)

    # Then press based on the keys
    if up:
        gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
    if down:
        gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
    if left:
        gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
    if right:
        gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)

def update_buttons():
    # Map L → A
    if keyboard.is_pressed('space'):
        gamepad.press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
    else:
        gamepad.release_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_A)

    if keyboard.is_pressed('r'):
        gamepad.press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_B)
    else:
        gamepad.release_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_B)
    if keyboard.is_pressed('q'):
        gamepad.press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_X)
    else:
        gamepad.release_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_X)
    if keyboard.is_pressed('e'):
        gamepad.press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_Y)
    else:
        gamepad.release_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_Y)
    if mouse.is_pressed(button="right"):
        gamepad.left_trigger(value=255)
    else:
        gamepad.left_trigger(value=0)
    if mouse.is_pressed(button="left"):
        gamepad.right_trigger(value=255)
    else:
        gamepad.right_trigger(value=0)
    if keyboard.is_pressed('3'):
        gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
    else:
        gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
    if keyboard.is_pressed('1'):
        gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)
    else:
        gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)


    

def right_jostick():
   
    global prev_mouse_x, prev_mouse_y

    mouse_x , mouse_y = mouse.get_position()

    dx = mouse_x - prev_mouse_x
    dy = mouse_y - prev_mouse_y

    prev_mouse_x = mouse_x
    prev_mouse_y = mouse_y


    position_x = int(min(32767,max((CENTRE + dx*mouse_sensitivity),-32768))) 
    position_y = int(min(32768,max((CENTRE + dy*mouse_sensitivity),-32767))) 

    if abs(dx) > 0 or abs(dy) > 0:
        last_right_x = position_x
        last_right_y = position_y
    else:
        # Slowly return to center when no mouse movement
        last_right_x = 0
        last_right_y = 0

    gamepad.right_joystick(x_value=last_right_x, y_value=-last_right_y)

def left_joystick():
    x = 0
    y = 0

    if keyboard.is_pressed('w'):
        y = 32767
    elif keyboard.is_pressed('s'):
        y = -32767

    if keyboard.is_pressed('a'):
        x = -32767
    elif keyboard.is_pressed('d'):
        x = 32767

    gamepad.left_joystick(x_value=x, y_value=y)



print("Controls: W/A/S/D = D‑Pad | L = A button | K = B button | ESC = Quit")

try:
    while not keyboard.is_pressed('='):
        x, y = pyautogui.position()

        # Check if mouse is near any edge
        if (
            x < EDGE_THRESHOLD
            or y < EDGE_THRESHOLD
            or x > width - EDGE_THRESHOLD
            or y > height - EDGE_THRESHOLD
        ):
            # Move mouse to center
            pyautogui.moveTo(center_x, center_y)

        time.sleep(0.01)
        update_dpad()
        update_buttons()
        right_jostick()
        left_joystick()
        gamepad.update()
        time.sleep(0.01)
except KeyboardInterrupt:
    pass

print("Exiting…")
