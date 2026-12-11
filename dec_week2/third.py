pos = -1

def search(list, n):
    i = 0

    while i < len(list):
    
        if list[i] == n:
            globals()['pos'] = i
            return True
        i+=1
    
    return False


list = [ 5,8,4,6,9,2 ]
n = int(input("Enter a number :"))
print(list)
if search(list, n):
    print(f"fount at {pos}th position")
else:
    print("NOT found ..")