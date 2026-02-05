## map filter and zip

a = [1,2,3,4,5]

result = map(lambda x : x*2,a)

print(list(result))

a = [1,2,3,4,5]

def double(x):
    return x * 2

result = map(double,a)

print(list(result))

# filter 

def even(x):
    if x % 2 == 0:
        return True
    else:
        return False
    
a = [1,2,3,4,5,6,7]

result = filter(even, a)

print(list(result))