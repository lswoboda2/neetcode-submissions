from typing import List, Tuple


def best_student(scores: List[Tuple[str, int]]) -> str:
    l = []
    s = 0
    for i, tup in enumerate(scores):
        name, score = tup[0], tup[1]
        if score > s:
            s = score
            target = name
    return target



# do not modify below this line
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 100)]))
print(best_student([("Alice", 90), ("Bob", 100), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 90), ("Charlie", 80), ("David", 100)]))
