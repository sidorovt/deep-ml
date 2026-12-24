import numpy as np

def f_score(y_true, y_pred, beta):
    """
    Calculate F-Score for a binary classification task.

    :param y_true: Numpy array of true labels
    :param y_pred: Numpy array of predicted labels
    :param beta: Weight of recall relative to precision (beta > 1 favours recall)
    :return: F-Score rounded to three decimal places
    """
    tp = ((y_pred == 1) & (y_true == 1)).sum()
    fp = ((y_pred == 1) & (y_true == 0)).sum()
    fn = ((y_pred == 0) & (y_true == 1)).sum()
    
    p = tp / (tp + fp)
    r = tp / (tp + fn)

    if beta** 2 * p + r == 0:
        return 0.0

    f_beta = (1 + beta**2) * (p * r) / (beta**2 * p + r)
    return round(f_beta, 3)
