# here the kwargs is used to accept keyword arguments that are passed to the funciton in the form of a dictionary .. 


def marks(**kwargs):
    # here kwargs is a dictionary of all the values passes and can be accessed with the help of the keys value .. 
    for item in kwargs.keys():
        print(item)
        print(kwargs[item])


marks(aditya=99, ishika=100, shubam=60, shruti=89)
