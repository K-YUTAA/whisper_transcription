from pynput import keyboard
import threading

class HotkeyListener:
    def __init__(self, activation_key, on_start, on_stop):
        self.activation_key = activation_key # Not strictly used for parsing anymore if hardcoded to Ctrl, but kept for config
        self.on_start = on_start
        self.on_stop = on_stop
        self.listener = None
        self.is_pressed = False
        
    def start(self):
        self.listener = keyboard.Listener(
            on_press=self.on_press,
            on_release=self.on_release
        )
        self.listener.start()
        self.listener.join()

    def on_press(self, key):
        # Check for Left Control
        if key == keyboard.Key.ctrl_l:
            if not self.is_pressed:
                self.is_pressed = True
                self.on_start()

    def on_release(self, key):
        if key == keyboard.Key.ctrl_l:
            if self.is_pressed:
                self.is_pressed = False
                self.on_stop()
