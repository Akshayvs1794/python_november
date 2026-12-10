#swap 2 numbers 

a = 5
b = 6
print(f"a = {a} , b = {b}")

#method 1: using temp variable 
# temp = a
# a = b
# b = temp

#method2 : without third variable
# a = a + b # 5 + 6 = 11 
# b = a - b # 11-16 = 5
# a = a - b # 11-5 = 6

#method3 : with XOR ^

# a = a ^ b
# b = a ^ b
# a = a ^ b

#method4 : 

a,b = b,a

print("after swapping ..")
print(f"a = {a} , b = {b}")