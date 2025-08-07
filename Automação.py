import pyautogui
import time
import pyperclip


pyautogui.hotkey('win','r')
pyautogui.write('notepad')
pyautogui.press('enter')

time.sleep(2)

pyautogui.write('Ola estou automatizado')
time.sleep(2)
pyautogui.hotkey('ctrl','s')
time.sleep(2)
pyautogui.press('enter')