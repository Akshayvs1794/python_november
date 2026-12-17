#filter with lambda in python
# print only even numbers

nums = [ 3,2,6,8,2,9,7 ]

# def eves(n):
#     return n%2==0; 

evens = list(filter(lambda n: n%2==0, nums))

print(evens)