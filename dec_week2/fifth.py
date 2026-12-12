#selection sort in python

nums = [ 5,3,8,6,7,2 ]
minpos = -1
def s_sort(nums):
    for i in range(len(nums)-1):
        globals()['minpos'] = i
        # print(nums)

        for j in range(i,len(nums)):
            if nums[j] < nums[minpos]:
                globals()['minpos'] = j
        nums[i],nums[minpos] = nums[minpos],nums[i]
        print(nums)

s_sort(nums)
print(nums)
# print(minpos)
# for i in range(len(nums)-1):
#     print(i)