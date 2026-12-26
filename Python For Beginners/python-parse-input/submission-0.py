from typing import List


def read_integers() -> List[int]:
    i = input()
    i_list = i.split(",")
    k = []
    for j in i_list:
        k.append(int(j))
    return k


# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
