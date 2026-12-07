import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    loss = (np.sum((y_true - X @ w) ** 2) / X.shape[0]) + alpha * np.sum(w**2)

    return loss
