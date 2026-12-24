
from collections import Counter

def confusion_matrix(data):
    # brute force
    # создать словарь исходов
    # по именам присвоить счётчики, начинаем с нуля
    # проходим циклом по данным и прописываем условия для каждого и если совпадает увеличиваем счётчик на 1
    # возвращаем результат по обращению по ключу
    result = {"TP": 0, "FN": 0, "FP": 0, "TN": 0}

    for pair in data:
        if pair[0] == 1 and pair[1] == 1:
            result["TP"] += 1
        elif pair[0] == 1 and pair[1] == 0:
            result["FN"] += 1
        elif pair[0] == 0 and pair[1] == 1:
            result["FP"] += 1
        elif pair[0] == 0 and pair[1] == 0:
            result["TN"] += 1
    
    return [[result["TP"], result["FN"]], [result["FP"], result["TN"]]]