def add_two_numbers() -> int:
    i = input()
    i_list = i.split(',')
    k = []
    for j in i_list:
        k.append(int(j))
    return sum(k)



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
