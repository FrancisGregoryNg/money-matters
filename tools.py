import os
import subprocess
import readchar

def num_select(choices:list[int]):
    
    def retry():
        print("Invalid selection. Try again.")
        key = num_select(choices)
        return key
    
    try: 
        key = int(readchar.readkey())
        if key not in choices:
            key = retry()
    except ValueError:
        key = retry()

    return key

def clear_terminal():
    subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)