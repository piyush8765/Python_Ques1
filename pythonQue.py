
for i in range(5):
    print(i)

count =0
while count<5:
    print(count)
    count+=1


for i in range(1,11):
    print(i)




# sum of numbers(while loop)

num = int(input("Enter the number"))
sum = 0
while num > 0:
    sum += num
    num -= 1
print(sum)


# multiplication table(for loop)  


num = int(input("Enter the number"))
for i in range(1,11):
    print(num,"*",i,"=",num*i)


# factorial(while loop)

num = int(input("Enter the number"))
fact = 1
while num > 0:
    fact *= num
    num -= 1
print(fact)


# Reverse number(while loop)

num = int(input("Enter a number"))
rev = 0
while num >0:
    digit =num %10
    rev = rev*10 +digit
    num =num//10
print(rev)    

# even number (for loop)

for i in range(1,51):
    if i%2==0:
        print(i)


# sum of digit 

num = int(input("Enter the number"))
sum = 0
while num > 0:
    digit = num % 10
    sum += digit
    num //= 10
print(sum)


# pattern printing

for i in range(1,5):
    for j in range(1,i+1):
        print("*",end=" ")
    print()   

# Reverse pattern printing

for i in range(4,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()


