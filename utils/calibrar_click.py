import pyautogui
import time

print("📌 Coloca el cursor sobre el botón")
time.sleep(5)  # Te da tiempo para posicionarte
print("🖱️ Coordenadas detectadas:", pyautogui.position())