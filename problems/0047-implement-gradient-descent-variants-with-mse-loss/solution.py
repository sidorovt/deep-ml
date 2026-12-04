import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    w = weights.copy()
    m = X.shape[0]
    
    for epoch in range(n_epochs):
        if method == 'batch':
            k = m
            X_b = X
            y_b = y

            g = (2 / k) * X_b.T @ (X_b @ w - y_b)

            w = w - learning_rate * g

        elif method == 'stochastic':
            for i in range(m):
                k = 1
                X_b = X[i:i+1]
                y_b = y[i:i+1]

                g = g = (2 / k) * X_b.T @ (X_b @ w - y_b)

                w = w - learning_rate * g

        elif method == 'mini_batch':
            for i in range(0, m, batch_size):
                X_b = X[i:i+batch_size]
                y_b = y[i:i+batch_size]
                k = X_b.shape[0]

                g = (2 / k) * X_b.T @ (X_b @ w - y_b)

                w = w - learning_rate * g

    return w

