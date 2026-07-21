print("Hello world!!") #1
print(9//3 ,"is same as: ", 9/3) #2
print(5**3) #3 (to the power)
# print( 5 + _ )  # 5 + prev value

# any string : Debarup is invalis in python, you have to put it within " " or within ' ' : "Debarup" or 'Debarup'
# print('Debarup's Hello world!!')
print("Debarup's Hello world!!") #4
print('Debarup\'s "World" ') #5  i want to print : Debarup's "World" 
print('Debarup ' * 6)  #6 Debarup 6 times
# print('C:\Users\User\OneDrive\Desktop\newfile') - has slash ('\')
print('C:\\Users\\User\\OneDrive\\Desktop\\newfile') #7.

# string concatination
print('debarup' 'sarkar') #8  o/p : debarupsarkar
print('debarup ' 'sarkar') #9 # single space after debarup

name = 'Archita'
print(name + " Ghatak") #10 has space before ghatak

text1 = 'Debarup'
print(text1[2]) #11  2nd index
print(text1[-1]) #12  last index o/p : p
#  print(text1[7]) #12  last index o/p : IndexError: string index out of range

# i want arup from Debarup - 
print(text1[3 : 7]) #13 syntax trxt[startIndex : endIndex+1] - means include startIndex , exclude endIndex 
print(text1[3 : 9]) #13 still print arup , endIndex doesn't matter
print(text1[3:]) #13 left endIndex empty , still print arup

text2 = "sarkar"
print(len(text2)) #14 string length o/p: 6  (s a r k a r)

num1 = 8*3
print(num1) #15

#List in Python : 

numList = [45, 87, 21, 24, 99]

print(numList[0]) #16 print the 0'th index, o/p : 45
print(numList[4]) #16 print the 4'th index, o/p : 99
# error exmpl : print(numList[5]) #16 IndexError
print(numList[-1]) #16 print the 4'th index, o/p : 99

#slicing :

print(numList[2:4]) #17 will print 2nd to (4-1)th index, o/p: [21, 24]

print(numList[2:5]) #18 will print 2nd to 4th index, o/p: [21, 24, 99]
print(numList[2: ]) #19 it will also print 2nd to 4th index, o/p: [21, 24, 99]

#you can have mix datatypes values within a List :
mix = [24,'dev','debarup' , 24.6]  # this is valid 

# List of lists : 
mixLists = [numList, mix ]   
print(mixLists) #20. o/p: [[45, 87, 21, 24, 99], [24, 'dev', 'debarup', 24.6]]

print(mixLists[0]) #21 will print 0'th index - numlist, o/p:  [45, 87, 21, 24, 99] 

#len(mixLists) -> 2 
print(mixLists[0][1])  #22 will print 1st index of first element of mixLists, o/p : 87
print(mixLists[1][2])  #23 o/p :  debarup

# combine or concatenation : 
combine = numList + mix 
print(combine)  #24 o/p : [45, 87, 21, 24, 99, 24, 'dev', 'debarup', 24.6]

#methods : 

# 1. append() : add at the end -
mix.append(33) # it will add 33 at the end of the list element of mix
print(mix)  #25 o/p : [24,'dev','debarup' , 24.6, 33]

# 2. count(X) : give counts of X inside the List
newListCount = [2, 3, 2, 24, 6, 6, 2, 0]
print(newListCount.count(2)) #26 give the count of 2, o/p: 3 (2 is 3 times present)
print(newListCount.count(5)) #27 give 0, as no 5 found

# 3. insert(index, add value) : insert/add a val in some particular index
#this operation you can't do in string, in python strings are immutable
newListCount.insert(1,55) # at index 1 add 55
print(newListCount) #28  o/p : [2, 55, 3, 2, 24, 6, 6, 2, 0]

#4. remove() : remove a val from list 
newListCount.remove(55) #  55 will be removed
print(newListCount) #29  o/p : [2, 3, 2, 24, 6, 6, 2, 0]

# NOTE : if there is multiple occurances of same value, then remove() will remove the first occurance only

newListCount.remove(2) #  first occurrence of 2 will be removed
print(newListCount)  #30  o/p : [3, 2, 24, 6, 6, 2, 0] (55 deleted earlier)

# 5. pop() : Remove using index value 

newListCount.pop(2) # element of 2nd index will be removed
print(newListCount) #31  o/p : [3, 2, 6, 6, 2, 0]

# 6. del keyword : delete from indexA to indexB 
del newListCount[1:5]  # it will delete from index 1 to 4 (5-1)
print(newListCount)   #32. o/p : [3, 0]

# 7. extend() : insert / add multiple values 

newListCount.extend([44, 55, 2, 6, 0, 12])
print(newListCount) #33. o/p : [3, 0, 44, 55, 2, 6, 0, 12]

# Replacing values :
newListCount[2:5] = [99, 100]
print(newListCount) #34 will replace the value at index 2 to 4 with the given value  o/p : [3, 0, 99, 100, 6, 0, 12]

#inbuild function - 
# list.sort() 
# list.reverse()
print(min(newListCount) ) #35. will give the minimum number present in the list o/p : 0

print(max(newListCount))  #36. will give max num o/p: 100

print(sum(newListCount))  #37. will give sum of all numbers present in list o/p : 220
#print(sum(combine))  #TypeError: unsupported operand type(s) for +: 'int' and 'str'

nameList = ['Dev', 'Archi' , 'Xerox' , 'Zebra' , 'Suvam', 'zion']
print(min(nameList)) # 38. return Archi as A comes first
print(max(nameList)) #39.  return zion

#sum(nameList) # type error


##################
#     tuple      #
##################

# Tuple is immutable, but list is Mutable

tup0 = (2, 5 , 6 , 3 , 14)
tup1 = 2, 5 , 6 , 3 , 14  #This is also valid
tup2 = (2, 3.5, "dev", False, 10.0)  #This is also valid 

print(type(tup0))  # 40 o/p : <class 'tuple'>

tu = (1)
print(type(tu)) # it will give <class 'int'> ! then how to declare single tuple

# single tuple 
SingleTup = (1,)
print(type(SingleTup)) #41 o/p : <class 'tuple'>

# similarly to List - max, min, sum, len function also work with tuple

tup = (3, 5 , 6 , 8 , 14)

print(tup.count(3)) #42 give occurance of 3 o/p : 1

# i have : tup2 = (2, 3.5, "dev", False, 10.0)
num, num1, name, bool, nm = tup2 
print(num) # o/p : 2
print(num1) # o/p : 3.5
print(name)  # o/p : dev
print(bool)  # o/p : False
print(nm)  # o/p : 10.0

# presence check : 

print(3 in tup2)  # o/p will be False as 3 is not in tup2
print(3.5 in tup2)  # o/p : True
print('Dev' in tup2) # False  - D is capital here 
 



##################
#      SET       #
##################

# Set - it is collections of Unordered unique elements

set1 = {23, 56, 78, 21, 56, 23}
print(set1) # o/p : {56, 21, 78, 23} - unique , order changed as saved on based on the hash value
print(len(set1)) # o/p : 4  as set1 is : {56, 21, 78, 23}

#empty set :  
#set2 = {} # WRONG : {} This is dictionary 
set2 = set() 
print(type(set2))  # o/p : <class 'set'>

# in set we can perform union, intersection as well



##################
#   Dictionary   #
##################

dictData = {0:34, 1:35, 2:67, 3:8}
print(dictData[2])  # o/p : 67

dictData1 = {1:34, 2:35, 4:67, 5:8}
print(dictData1[2]) # o/p : 35

dictDataA = {"Dev":"Love", 2:37, "debarup":99, "Archi":21, "Archi":99}
print(dictDataA['Dev']) # o/p : Love
print(dictDataA['Archi']) # o/p : 99  - last value
print(dictDataA['debarup']) # o/p : 99 

print(dictDataA) # {'Dev': 'Love', 2: 37, 'debarup': 99, 'Archi': 99}
# so, we can say the keys are set (unique) and values are List

# similarly get data with diff syntax  =>  .get()

print(dictDataA.get('Dev'))  # o/p : Love
print(dictDataA.get(3)) # It will give None, o/p: None
print(dictDataA.get(1, 'Not Found')) # specify the value "Not Found"

# CREATING DICTIONARY - 

#1. Define Keys : 
keys = {"dev" , "Archi", 21, 24}
#2. Define pairs :
pair = {24, 21, 99, 10}

newDict = dict(zip(keys, pair))

print(newDict) 



##################
#     Range      #
##################

r = range(0, 10)
print(type(r)) # o/p : <class 'range'>
print(list[range(2,10)]) #o/p : list[range(2, 10)]
print(set(r)) # o/p : {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}

print(set(range(2,10))) # o/p : {2, 3, 4, 5, 6, 7, 8, 9}

print(set(range(2,11, 2))) #  2 to (11-1), with each diff 2 => means even number from 2 to 10 , o/p : {2, 4, 6, 8, 10}

print(set(range(3,12, 3))) # o/p : {3,6,9}




###########=========############

#1. output : Hello World
#2. 3 is same as:  3.0
#3. 125
#4. Debarup's Hello world!!
#5. Debarup's "World" 
#6. Debarup Debarup Debarup Debarup Debarup Debarup 
#7. C:\Users\User\OneDrive\Desktop\newfile # '\' - it cancel the specia;l meaning
#8. debarupsarkar
#9. debarup sarkar 
#10. Archita Ghatak
#11. b
#12. p
#13. arup
#13. arup
#13. arup
#14. 6
#15. 24
#16. 45
#16. 99
#17. [21, 24]
#18 [21, 24, 99]
#19. [21, 24, 99]