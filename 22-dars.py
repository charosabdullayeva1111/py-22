#17.01.2025
#mavzu:faktariol va ildizni topish
import math
i = int(input())
while i<10:
     i += 1
     def bolish(a,b):
         return a/b
     def kvadrat(a):
         return a**2
     def qushish(a,b):
         return a+b
     def faktariol(a):
        n = 1
        for x in range(1, a+1):  
           n = n * x
        return n
     def ildiz(a):
        return math.sqrt(b)
         
     print("1. bolish")
     print("2. kvadrat")
     print("3. qushish")
     print("4. faktariol")
     print("5. ildiz")
     a = int(input()) 
     if a==1 or a==2 or a==3 or a==4 or a==5:
        b=int(input("1-son: "))
        if a==1:
           c =int(input("2-son: "))
           qushish(b,c)
        elif a==2:
           c =int(input("2-son: "))
           bolish(b,c) 
        elif a==3:
           kvadrat(b)
        elif a==4:
           faktariol(b)
        elif a==4:
           ildiz(b) 