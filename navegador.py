import pyautogui
import time
import pyperclip

pyautogui.hotkey('win','r')
pyautogui.write('chrome')
pyautogui.press('enter')

time.sleep(3)

pyautogui.click(400,150)

pyautogui.write("https://www.youtube.com")
pyautogui.press('enter')



pyperclip.copy('senac')
pyautogui.hotkey('ctrl', 'y')
pyautogui.press('enter')


