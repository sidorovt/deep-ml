
def performance_metrics(actual: list[int], predicted: list[int]) -> tuple:
    tp = fp = tn = fn = 0
    for y_true, y_pred in zip(actual, predicted):
        if y_pred == 1 and y_true == 1:
            tp += 1
        elif y_pred == 1:
            fp += 1
        elif y_true == 1:
            fn += 1
        else:
            tn += 1

    confusion_matrix = [[tp, fn], [fp, tn]]

    accuracy = (tp + tn) / (tp + tn + fp + fn)
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    f1 =  2 * precision * recall / (precision + recall)
    specificity = tn / (tn + fp)
    negativePredictive = tn / (tn + fn)

    return confusion_matrix, round(accuracy, 3), round(f1, 3), round(specificity, 3), round(negativePredictive, 3)
