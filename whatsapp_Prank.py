import pyautogui
import webbrowser as wb
import time

# Open WhatsApp Web
wb.open("https://web.whatsapp.com")

# Wait for QR scan
time.sleep(30)

# Click on search box (adjust x, y if needed)
pyautogui.click(300, 200)
time.sleep(2)

# Contact name
contact_name = "krins"   # yaha contact ka exact naam likho

# Search contact
pyautogui.typewrite(contact_name)
time.sleep(2)
pyautogui.press("enter")
time.sleep(2)

# Message to send
message = "hello"

# Send message 5 times
for i in range(5):
    pyautogui.typewrite(message)
    pyautogui.press("enter")
    time.sleep(1)
