def log_decorator(func):
    def wrapper():
        print("message avant")
        func()
        print("message après")

    return wrapper


@log_decorator
def function_test():
    print("Cette fonction ne prend pas d'arguments.")


function_test()
