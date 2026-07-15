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
print(num1) #13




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
#13. 24