def fib(n):
   if n<=2:
       return 1
   return (fib(n-1)+fib(n-2))
n=int(input("enter the term:"))
print("the fibonacie sequance value is:",fib(n))
