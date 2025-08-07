import pyautogui
import time
import pyperclip


pyautogui.hotkey('win','r')
pyautogui.write('chrome')
pyautogui.press('enter')

time.sleep(3)

pyautogui.click(400,150)


pyautogui.write("https://www.lipsum.com/")
pyautigui.press('enter')
time.sleep(3)



