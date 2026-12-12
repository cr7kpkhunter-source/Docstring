def cube(Number):
    return Number*Number*Number
def num(Number):
    if Number  % 3==0:
        return cube(Number)
    else:
        return False
print(num(9))
print(num(4))