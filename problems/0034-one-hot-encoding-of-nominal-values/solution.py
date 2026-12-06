import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

def to_categorical(x, n_col=None) -> np.array:
    if n_col is None:
        n_col = np.max(x) + 1
    
    x_reshaped = x.reshape(-1, 1)

    categories = [np.arange(n_col)]

    encoder = OneHotEncoder(categories=categories, sparse_output=False)
    return encoder.fit_transform(x_reshaped)