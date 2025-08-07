import pyautogui
import time
import pyperclip

pyautogui.hotkey('win', 'd')
time.sleep(1)

pyautogui.hotkey('win','r')
pyautogui.write('notepad')
pyautogui.press('enter')

time.sleep(2)


pyautogui.write('automatizado')
pyautogui.hotkey('ctrl','s')
time.sleep(1)


pyautogui.hotkey('alt', 'f4')
time.sleep(1)


