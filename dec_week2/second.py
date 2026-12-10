#Linear search
#WAP to search an element from list
pos = -1

def search(list, num):
    i = 0
    while i < len(list):
        if list[i] == num:
            globals()['pos'] = i
            return True
        i+=1

    return False

list = [ 5,8,4,6,9,2 ]
num = 8

if search(list,num):
    print(f"found at {pos} th position ")
else:
    print("Not found")