"""args and kwargs in python helps a function accept variable arguments in the form of a tuple"""

# for example

sum1 = lambda a, b: a + b
print(sum1(56, 44))
try:
    print(sum1(9, 12, 3))
    # this will throw an error because the number of parameters do not match the input expression types
except Exception as err:
    print("error occured :", err)


# this problem can be solved with args
from functools import reduce


def sum(*args):
    # args is a variable that will contain all the values passed to sum function in the form of a tuple
    print(args)
    if len(args) > 1:
        # reduce is a higher order function that takes a function and an iterable and reduces it to a sigle value
        return reduce(
            lambda a, b: a + b, args
        )  # here lambda function is a function and the parameter is an iterable
    else:

        if args:
            return args[0]
        else:
            try:
                raise IndexError("arguments passed are empty!")
            except Exception as err:
                print(err)
                print(type(err))


print(sum(4))
print(sum(89, 34, 45))
print(sum(89, 34, 45, 56862))
print(sum(89, 34))
print(sum())
