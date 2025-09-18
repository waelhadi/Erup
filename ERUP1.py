import os
import sys
from termcolor import colored
import time

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')




Get_aobsh = "1"
print(colored(f"[×]  : {Get_aobsh}", "cyan"))
time.sleep(0)

if os.name == "nt":  
    os.system(f'start cmd /k python "{sys.argv[0]}"')
else:  
    os.system(f'gnome-terminal -- python3 "{sys.argv[0]}"')

clear()
print(colored("🚀 تم فتح البلاغ في نافذة منفصلة!", "green"))
