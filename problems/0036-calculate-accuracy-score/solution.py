import numpy as np

def accuracy_score(y_true: np.ndarray, y_pred: np.ndarray):
    tp = ((y_pred == 1) & (y_true == 1)).sum()
    tn = ((y_pred == 0) & (y_true == 0)).sum()
    fp = ((y_pred == 1) & (y_true == 0)).sum()
    fn = ((y_pred == 0) & (y_true == 1)).sum()

    accuracy = (tp + tn) / (tp + tn + fp + fn)
    return accuracy