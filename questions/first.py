#fibbinacci sequence in python
def fibo(n):

    a = 0
    b = 1

    if n==1:

        print(a)
        print(b)

    else:

        for i in range(2, n):
            c = a + b
            a = b
            b = c
           
            if c >=100:
                break
            
            print(c)

x = int(input("Enter number : "))

fibo(x)