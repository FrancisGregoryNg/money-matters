import pandas as pd
import numpy as np
from tools import *

tax_rates = pd.DataFrame(
    data = [
        (250_000, 0),
        (400_000, 20),
        (800_000, 25),
        (2_000_000, 30),
        (8_000_000, 32),
        (np.inf, 35)
    ],
    columns = ["until", "%_rate"]
)

tax_rates.insert(
    loc=0, 
    column="from", 
    value=tax_rates["until"].shift(1).fillna(0)
)

tax_rates["incremental_tax"] = (
    (tax_rates["until"] - tax_rates["from"]) * tax_rates["%_rate"] / 100
)

tax_rates["prior_cumulative_tax"] = (
    tax_rates["incremental_tax"].cumsum().shift(1).fillna(0)
)

def net_income():
    menu = '''
[Net Income]:
1. Calculate for a specific month
2. Calculate for the year

0. Go back to main menu
'''        
    choices = [0,1,2]
    while True:
        clear_terminal()
        print(menu)
        mode = num_select(choices)
        match mode:
            case 0:
                return
            case 1:
                break
            case 2:
                break
    return