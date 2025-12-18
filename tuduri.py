import math
import builtins

def print(input):
    if math.isnan(input):
        builtins.print("ボクnanなの")
    else:
        builtins.print(input)

def str(input):
    if math.isnan(input):
        return "ボクnanなの"
    else:
        return builtins.str(input)