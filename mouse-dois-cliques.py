import pyautogui
import time

pyautogui.hotkey('win', 'd')
time.sleep(1)

time.sleep(2)
pyautogui.doubleclick(x=500, y=300)

pyautogui.click(x=500, y=300)

pyautogui.rightclick(x=500, y=300)
