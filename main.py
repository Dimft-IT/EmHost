import subprocess
from pathlib import Path
import socket
import os
from tkinter import filedialog

if os.name == 'nt':
    node_path = r"C:\Program Files\nodejs"
    if node_path not in os.environ["PATH"]:
        os.environ["PATH"] += os.pathsep + node_path
    ip = socket.gethostbyname(socket.gethostname())
    print('Welcome to EasyMediaHost!')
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
else:
    print('Welcome to EasyMediaHost!')
    print('')
    print('<INFO> Please, choose folder with yuor web-server files...')
    folder = filedialog.askdirectory()
    if not folder:
        while not folder:
            print('<INFO> Please, choose folder.')
            folder = filedialog.askdirectory()
    print("\u001b[2J\u001b[H", end="")
    print('<INFO> INSTALLING/UPDATING NODE.JS LTS... PLEASE, WAIT')
    commands = [
        'curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash',
        '. "$HOME/.nvm/nvm.sh" && nvm install --lts',
        '. "$HOME/.nvm/nvm.sh" && nvm use --lts',
    ]
    for i in commands:
        subprocess.run(i, shell = True, executable='/bin/bash')

    nvm_bins = sorted(Path.home().glob('.nvm/versions/node/v*/bin'))
    if nvm_bins:
        os.environ["PATH"] = str(nvm_bins[-1]) + os.pathsep + os.environ["PATH"]

    ip = subprocess.check_output(['hostname', '-I'], text=True).split()[0]

    print("\u001b[2J\u001b[H", end="")
    print('<INFO> DONE! INSTALLED/UPDATED NODE.JS LTS')
    print('<INFO> The console may prompt you to install the "serve" library.')
    print(f'<INFO> RUNNIG SERVER IN FOLDER {folder}')
    print(f'YOUR WEBSITE ADRESS: {ip}:8000')
    subprocess.run('npx serve -l 8000', cwd = folder, shell = True)
