#map in python
#multiply each number by 2
nums = [ 3,2,6,8,2,9,7 ]

# def mulBytwo(n):
#     return n*2

print(nums)
# doubles = list(map(mulBytwo, nums))

doubles = list(map(lambda n:n*2,nums))

print(doubles)