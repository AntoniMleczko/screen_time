import json

# 1. Wczytaj plik
with open("config.json", "r") as plik:
    dane = json.load(plik)

# 2. Wyciągnij tylko jeden parametr (jeśli go nie ma, zwróci 0)
czas = dane.get("chrome.exe", 0)

print(czas)