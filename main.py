import time
import rich 
import subprocess
import os
import rich
from rich.syntax import Syntax
from rich.console import Console
from rich.progress import track
from rich.table import Table



import tkinter as tk

import tkinter.messagebox as msgbox

print("#Deep Ace/#Meta Ace")

time.sleep(5)

print("protikol start...........")

time.sleep(5)

print("|OSINT INTERNET ANALITIK|")

time.sleep(3.777)

print("|создано >>> HACKER-ANONIM|")



time.sleep(1)
for i in track(range(100), description="[cyan]Загрузка Deep Ace/Meta Ace..."):
    time.sleep(0.08)  # Симуляция работы

console = Console()
console.print("OSINT, [bold magenta]Activ![/bold magenta] ⚠️", style="bold green")

time.sleep(3)

onion = input("запустить Deep ACE/Meta ACE  (ВВЕДИТЕ: start) >>> ")

print(f"DEBUG: ты ввёл: '{onion}'")


if onion == "start":
    print("DEBUG: зашли в ветку deep")    # <-- ОБЯЗАТЕЛЬНО
    base_dir = os.path.dirname(os.path.abspath(__file__))
    # Ищем файл в папке OSINT PROGRAM
    target = os.path.join(base_dir, ".core", "deep_ace.py")# запустится только в .core !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    print(f"DEBUG: ищем файл: {target}")
    console = Console()
    console.print("[Отладка]:Meta Ace , [bold magenta]на даный момент не работает на версии <1.0> ![/bold magenta] ⚠️", style="bold green")
    time.sleep(1)
    print("будет добавлен в версии <2.0>")
    if os.path.isfile(target):
        print(f"✅ Файл найден, запускаю: {target}")
        subprocess.run(["python", target])
      
    else:
        print(f"❌ Файл не найден: {target}")
        print("📂 Содержимое папки проекта:", os.listdir(base_dir))
        # Проверим, что внутри OSINT PROGRAM
        subfolder = os.path.join(base_dir, "OSINT PROGRAM")
        if os.path.isdir(subfolder):
            print("📂 Внутри OSINT PROGRAM:", os.listdir(subfolder))
    
  
   
    


    



