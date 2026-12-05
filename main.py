from modules import *
from tools import *

def main():
    menu = '''
Welcome to Money Matters!

[Mode Selection]
1. Bonds
2. Net income
3. Installments
4. Splitting

0. Exit

Key in your mode:
'''
    choices = [0,1,2,3,4]
    while True:
        clear_terminal()
        print(menu)
        mode = num_select(choices)
        match mode:
            case 0:
                return
            case 1:
                pass
            case 2:
                net_income()
            case 3:
                pass
            case 4:
                pass
if __name__ == "__main__":
    main()
