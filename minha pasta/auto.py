import os
import time
import pyautogui

# Minimiza todas as janelas (atalho: Win + D)
pyautogui.hotkey('win', 'd')
time.sleep(1)

# Caminho da pasta
desktop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
folder_path = os.path.join(desktop, 'minha pasta')
os.makedirs(folder_path, exist_ok=True)

# Caminho do arquivo
file_path = os.path.join(folder_path, 'arquivo.txt')

# Cria o arquivo
with open(file_path, 'w') as f:
    pass

# Abre o arquivo com o bloco de notas
os.startfile(file_path)
time.sleep(1)

# Escreve no bloco de notas
pyautogui.write("automatizado")
time.sleep(2)

# Salva (Ctrl+S) e fecha (Alt+F4)
pyautogui.hotkey('ctrl', 's')
time.sleep(1)
pyautogui.hotkey('alt', 'f4')
