
def addition(*args):
    sum = 0
    for i in args:
        sum = sum + i 
    print(sum) 

addition(12,12)


def information(**kwargs):
    for i in kwargs:
        print("Your infoemation is \n")
        print(f"{i} : {kwargs[i]}")

information(name = "Hassan" , age = 17, occupation = "Ai/ML")


def decorate(func):
    def wrapper(*args,**kwargs):
        print("the addition of your number are")
        func(*args,**kwargs)
        print("i hope you like it")
    return wrapper

@decorate
def addition(a,b):
    print(f"your total is {a + b}")

addition(12,12)
