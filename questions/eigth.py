#reduce in python 
#return sum of all numbers from a list

from functools import reduce

nums = [ 3,2,6,8,2,9,7 ]

def sumOfList(n, m):
    return n + m

# sum = reduce(sumOfList, nums)
sum = reduce(lambda a,b : a+b, nums)
print(sum)