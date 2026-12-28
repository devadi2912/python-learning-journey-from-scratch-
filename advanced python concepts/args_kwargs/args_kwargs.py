"""both args and kwargs can be used together provides that the args (positional arguments) are passed first before the kwargs"""


def func(*args, **kwargs):
    print(args, type(args))
    print(kwargs, type(kwargs))


func(1, 2, 3, 4, jack=34, jill=89, marie=45)
