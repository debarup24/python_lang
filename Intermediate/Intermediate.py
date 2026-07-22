##################
#    Function    #
##################

#funtion for adding 2 numbers : 

def add():
    a=3
    b=7
    c=a+b

    print(c)

add()  # calling the functions 


def add_func(x, y): 
    
    p=x+y
    #print(p)
    return p

# x, y = map(int, input().split())  # Reading space-separated integer inputs
result = add_func(2, 4)   
print('RESULT :',result)


##################
#     Module     #
##################

# Module : A bunch of functions

from math import sqrt, ceil, pow     #importing sqrt, ceil from math module
import math

num = 25
#result = math.sqrt(num)
result = sqrt(num) # first need to import sqrt func from math module
result1 = ceil(98.3)
result2 = math.floor(98.5)
res = pow(5,3) # power : 5^3

print(result) # o/p : 5.0
print(result1) # o/p : 99
print(result2) # o/p : 98
print(res) # o/p : 125.0



###############################
# Swapping variable in python #    
###############################

a = 5
b = 6

a,b = b,a # as simple as it - tuple packing and tuple unpacking

print('a :', a)
print('b :', b)


###### Get Input from user ###### 

a = input("Enter first Num :")
b = input("Enter second Num :")

resAB =  (a+b)  # o/p ab , if a = 2, b=3, o/p => 23 , bcz in python inputs are string by default.
print("a+b is ",resAB) 

# for int input, we must do => 
# a1 = int(input("Enter a1 : "))
# b1 = int(input("Enter b1 : "))

# resA1B1 = (a1+b1) 
# print("a1+b1 is : ", resA1B1)

# p, q = map(int, input("Enter p & q two numbers separated by space: ").split())

# resPQ = (p+q) # o/p: p=2, q=3, o/p = 5
# print("p+q is ", resPQ) 



###### IF/ELSE Statement ###### 

num = 6 

if (num<3):
    print("true") 

else: 
    print("False")  # o/p: False

if (num%2 == 0):
    print("Even")   # o/p : Even

else:
    print("False")     



##############
#    Loop    #    
##############

## While Loop : 

i = 1

while i<=3:
    print('Debarup.') # it will print Debarup Sarkar 3 times
    print('Debarup Sarkar ', end = "") 
    i += 1


## For Loop : 
# print 0 -> n 

n = int(input("Enter n :"))

for i in range(n + 1):  #range(n) means : Loop from 0 to n - 1
    print(i, " " , end="") # for n=8, o/p : 0  1  2  3  4  5  6  7  8 

m = int(input("Enter m :"))
for j in range(m):
    if (m%3 == 0):
        print(m)  
   
    m -=1  
    j +=1





#####################
#  Break & Continue #    
#####################

for val in range(10):
    if val%3 == 0 :
        continue

    print(val) # o/p : 1 2 4 5 7 8  (skip, 3 6 9)


for val in range(8):
    if val == 5 :
        break

    print(val) # o/p : 1 2 4 5 7 8  (skip, 3 6 9)


#3:55:00