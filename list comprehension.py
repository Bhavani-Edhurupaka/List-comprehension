#LIST COMPREHENSION
#every list comprehension can be re-returned as a for loop but every for loop can not re-return in list comprehension
'''a=["codegnan","python","course"]     #output: ["CODEGNAN","PYTHON","COURSE"]
b=str(a)
print(b.upper())

for i in a:
    print(i.upper(),end=" ")'''

#syntax
#a=[expr for var in range/collection]

'''a=["codegnan","python","course"]   #output: ["CODEGNAN","PYTHON","COURSE"]
a=[i.upper() for i in a]
print(a)'''

'''a=[2,3,4,5,6,7,8,12,13]
#output:[4,9,16,25,36,49,64,144,169]
# method -1
a=[i*i for i in a]
print(a)
#method-2
a=[i**2 for i in a]
print(a)
#method-3
a=[pow(i,2)for i in a]
print(a)'''

'''a=["vja","hyd","vzg"]
a=[i.title() for i in a]
print(a)'''

#if-usage in list comprehension
'''a=[i for i in range(16) if i%2==0]
print(a)'''

'''a=[i*i for i in range(16) if i%2==0]
print(a)'''

'''fruits=["banana","kiwi","dragon","berry","mango","apple"]
a=[i for i in fruits if "a" in i]
print(a)'''

'''fruits=["banana","kiwi","dragon","berry","mango","apple"]
a=[i for i in fruits if "a" not in i]
print(a)'''

#if-else usage in list comprehension
'''a=[i*i if i%2==0 else i*5 for i in range(21)] 
print(a)'''

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(5)]#method 1
c=[a[i]+b[i] for i in range(len(a))]#method 2
print(c)'''

#-----FUNCTIONS--------
#-> A function is a block of organized, reusable code and that is used to perform a single or multiple task.
#-> Python gives in-built functions like "print" and you can make your own function also they are known as user-defined function.
#-> Function blocks begin with the keyword "def" followed by the function name and parenthesis(()).

'''a=10
b=20
print("the sum is",a+b)
print("the difference is",a-b)
print("the product is",a*b)
a=100
b=200
print("the sum is",a+b)
print("the difference is",a-b)
print("the product is",a*b)
a=1000
b=2000
print("the sum is",a+b)
print("the difference is",a-b)
print("the product is",a*b)'''

'''def calculate(a,b):
    print("the sum is",a+b)
    print("the difference is",a-b)
    print("the product is",a*b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''def calculate(a,b):
    print("the integer division is",a//b)
    print("the modulo is",a%b)
    print("the square is",a**b)
calculate(1,2)
calculate(10,2)
calculate(5,2)'''

'''def add(a,b):
    print(a+b)
add(3,5)'''

'''def add():
    a=int(input("a="))
    b=int(input("b="))
    print(a+b)
add()'''

'''def combine():
    a=input()
    b=input()
    print((a+ " " +b).title())
combine()'''
