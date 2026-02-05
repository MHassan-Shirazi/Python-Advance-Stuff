class Animal:
    @property
    def show(self):
        print("Hello how are you")

obj = Animal()
obj.show

def decorate(func):
    def wrapper():
        print("i will print my self before the function")
        func()
        print("i will print after the function")
    return wrapper

@decorate
def hello():
    print("Hi i am Hassan")

hello()


def decorate(func):
    def wrapper(a,b):
        print("the addition of your number are")
        func(a,b)
        print("i hope you like it")
    return wrapper

@decorate
def addition(a,b):
    print(f"your total is {a + b}")

addition(12,12)