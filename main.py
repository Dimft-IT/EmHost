import subprocess
from pathlib import Path
import socket
import os
from tkinter import filedialog

node_path = r"C:\Program Files\nodejs"
if node_path not in os.environ["PATH"]:
    os.environ["PATH"] += os.pathsep + node_path
ip = socket.gethostbyname(socket.gethostname())
print('Welcome to EasyMediaHost!')
dir = Path(__file__).resolve().parent
print('')
print('<INFO> Please, choose folder with yuor web-server files...')
folder = filedialog.askdirectory()
if not folder:
    while not folder:
        print('<INFO> Please, choose folder.')
        folder = filedialog.askdirectory()
print("\u001b[2J\u001b[H", end="")
print('<INFO> INSTALLING/UPDATING NODE.JS LTS... PLEASE, WAIT')
subprocess.run('winget install -e --id OpenJS.NodeJS.LTS', shell = False)
print("\u001b[2J\u001b[H", end="")
print('<INFO> DONE! INSTALLED/UPDATED NODE.JS LTS')
print('<INFO> The console may prompt you to install the "serve" library.')
print(f'<INFO> RUNNIG SERVER IN FOLDER {folder}')
print(f'YOUR WEBSITE ADRESS: {ip}:8000')
subprocess.run('npx serve -l 8000', cwd = folder, shell = True)