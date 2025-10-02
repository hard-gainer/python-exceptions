# Напишите программу, которая вычисляет сумму списка целых чисел.
# Создайте свои собственные классы исключений для обработки ситуаций,
# когда в списке есть хотя бы одно чётное или отрицательное число.
# Используйте оператор raise для генерации исключений.

import random

class EvenNumberError(Exception):
    def __init__(self, val):
        self.val = val
    
    def __str__(self):
        return f"error: number must be odd, but got {self.val}"


class NegativeNumberError(Exception):
    def __init__(self, val):
        self.val = val
    
    def __str__(self):
        return f"error: number must be positive, but got {self.val}"


if __name__ == "__main__":

    rand_list = [random.randint(-5, 20) for _ in range(20)]
    allow_list = [i for i in range (1, 13, 2)]

    for elem in rand_list:
        try:
            if elem % 2 == 0:
                raise EvenNumberError(elem)
        
            if elem < 0:
                raise NegativeNumberError(elem)

        except (EvenNumberError, NegativeNumberError) as e:
            print(e)