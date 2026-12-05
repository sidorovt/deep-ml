import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    std = StandardScaler()
    standardized_data = std.fit_transform(data)
    
    min_max = MinMaxScaler()
    normalized_data = min_max.fit_transform(data)

    return np.round(standardized_data, 4), np.round(normalized_data, 4)