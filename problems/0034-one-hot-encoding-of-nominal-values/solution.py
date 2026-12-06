import numpy as np
import pandas as pd

def to_categorical(x, n_col=None) -> np.array:
    if n_col is None:
        n_col = np.max(x) + 1
    
    df = pd.get_dummies(x)

    df = df.reindex(columns=range(n_col), fill_value=0)

    return df.to_numpy(dtype=float)
