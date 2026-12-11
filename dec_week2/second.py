#Binary search
#WAP to search an element from list
pos = -1

def search(list, num):
    l = 0
    u = 0
    while l <= u:
        mid = ( l + u ) // 2
        if list[mid] == num:
            globals()['pos'] = mid
            return True 
        else:
            if list[mid] < num:
                l = mid + 1
            else:
                u = mid - 1

    return False

list = [ 2, 4, 5, 6, 8, 9 ]

num = int(input("Enter a number :"))
print(list)

if search(list,num):
    print(f"found at {pos}th position ")
else:
    print("Not found")