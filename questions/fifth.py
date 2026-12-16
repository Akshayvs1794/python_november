#annonymous function in python

#code without lambda
# def square(a):
#     return a*a

# result = square(5)

result = lambda a : a*a
print(result(5))

result2 = lambda a,b:a+b
print(result2(1,2))