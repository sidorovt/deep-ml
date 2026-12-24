import numpy as np
def precision(y_true, y_pred):
    tp = ((y_pred == 1) & (y_true == 1)).sum()
    fp = ((y_pred == 1) & (y_true == 0)).sum()

    if tp + fp == 0:
        return 0.0
    
    return tp / (tp + fp)
