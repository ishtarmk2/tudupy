import tuduri
import numpy as np

def main():
    print(np.float64(0.0) / np.float64(0.0)) #nan
    tuduri.print(np.float64(0.0) / np.float64(0.0)) #ボクなんなの

    nan_str = str(np.float64(0.0) / np.float64(0.0))
    print(nan_str + nan_str) #なんなん！？
    tuduri_str = tuduri.str(np.float64(0.0) / np.float64(0.0))
    print(tuduri_str + "。") #ボクなんなの。

if __name__ == "__main__":
    main()