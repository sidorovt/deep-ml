import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    predictions = X @ w

    n = X.shape[0]
    mse = np.sum((y_true - predictions)**2) / n

    reg = np.sum(w**2)

    loss = mse + alpha * reg
    return loss
