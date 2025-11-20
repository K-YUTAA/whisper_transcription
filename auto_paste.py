import pyautogui
import pyperclip
import time
import platform
import subprocess

class AutoPaste:
    def paste(self, text):
        if not text:
            return

        print(f"Pasting: {text}")
        
        # 1. Copy to clipboard
        try:
            pyperclip.copy(text)
            print("Text copied to clipboard.")
        except Exception as e:
            print(f"Clipboard error: {e}")
            return
        
        # Wait a bit for clipboard to update
        time.sleep(0.2)
        
        # 2. Paste
        system = platform.system()
        print(f"Simulating Paste (OS: {system})...")
        
        try:
            if system == "Darwin": # macOS
                # Use AppleScript to send Command+V
                # This is often more reliable than pyautogui on macOS
                script = 'tell application "System Events" to keystroke "v" using command down'
                subprocess.run(['osascript', '-e', script])
            else:
                # Windows/Linux
                pyautogui.hotkey('ctrl', 'v')
                
        except Exception as e:
            print(f"Auto-paste failed: {e}")
            print("Please press Cmd+V manually to paste.")
