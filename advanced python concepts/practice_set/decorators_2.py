# write a decorator timer which calculates how long a funciton takes to execute test it with a funciton that sums numbers from 1 to 1000000

from time import time


def timer(func):
    def wrapper(n):
        start_time = time()
        func(n)
        end_time = time()
        print(type(start_time), "time of the time object")
        print(
            "the time required in completing the operation is :",
            "\033[33m",
            end_time - start_time,
            "\033[0m",
        )

    return wrapper


@timer
def func(n):
    sum = 0
    for i in range(1, n + 1):
        sum = sum + i
    print(
        "\033[33m",
        sum,
        "\033[0m",
    )


func(1000000)
