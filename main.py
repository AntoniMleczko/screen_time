import win32gui
import win32process
import psutil
import time
import json

while True:
    time.sleep(1)

    # setup
    hwnd = win32gui.GetForegroundWindow()
    _, pid = win32process.GetWindowThreadProcessId(hwnd)

    try:
        # 3. Pobierz nazwę aplikacji na podstawie PID
        proces = psutil.Process(pid)
        nazwa_programu = proces.name()
        print(nazwa_programu)  # Wypisze np. "chrome.exe" zamiast "Odebrane (1) - Poczta - Google Chrome"
    except psutil.NoSuchProcess:
        print("Nie można zidentyfikować programu")

    # 1. Wczytaj plik
    with open("config.json", "r") as plik:
        dane = json.load(plik)

    # 2. Jeśli programu NIE MA w słowniku, dodaj go z wartością 0
    if nazwa_programu not in dane:
        dane[nazwa_programu] = 0

    dane[nazwa_programu] += 1

    # 3. Zapisz plik z powrotem
    with open("config.json", "w") as plik:
        json.dump(dane, plik, indent=4)
    


