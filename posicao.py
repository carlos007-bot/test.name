import pyautogui
import time

print("pressione o ctrl+c,para parar!")
while True:
    X,y = pyautogui.position()
    print(f"Posição atual do mouse: X={x} Y={y}", end="\r")

    