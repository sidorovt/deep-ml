import numpy as np

def bce_with_logits(logits, targets):
    """Mean BCE-with-logits loss, numerically stable, rounded to 4 decimals.

    Args:
        logits (torch.Tensor): 1-D raw logits.
        targets (torch.Tensor): 1-D binary targets in {0, 1}, same shape.

    Returns:
        float: mean loss rounded to 4 decimal places.
    """
    x = np.array(logits)
    y = np.array(targets)

    l = np.maximum(x, 0) - (x * y) + (np.log(1 + np.exp(-(np.abs(x)))))

    return round(float(np.mean(l)), 4)
