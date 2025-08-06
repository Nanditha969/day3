# finding unique number
list_1=[3,7,8,2,2,7,3]
first_sum=sum(list_1)
second_sum=sum(set(list_1))*2
res= second_sum - first_sum
print(res)
# factorial of number
n=int(input("enter a value:"))
fact=1
for i in range(n,1,-1):
    fact=fact*i
print(fact)

# sum of the multiples

n=int(input("enter a value:"))
s=0
for i in range(1,11):
    s+=n*i
print(s)

#triangle
n=int(input())
for i in range(1,n+1):
    print("* "*i)

#inverted triangle
n=int(input())
for i in range(n,0,-1):
    print("* "*i)
# to print number triangle
n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
     print(j, end=" ")
    print()

# to print number triangle
n=int(input())
for i in range(1,n+1):
    str1=" "
    for j in range(1,i+1):
     str1=str1+str(j)+" "
    print(str1)

#pyramid
n=int(input())
for i in range(1,n+1):
    print(" "*(n-i)+"* "*i)


#hallow triangle
n=int(input())
for i in range(1,n+1):
    if i==1 or i==n:
        print("* "*i)
    else:
        print("*"+" "*(2*i-3)+"*")

# binary seach
list_1=[1,2,3,4,5,6,7,8,9,10]
target=11
start=1
end=9
index=-1
while(start<=end):
    middle=(start+end)//2==9
    if list_1[middle]==target:
        index=(middle)
        break
    elif list_1[middle]>target:
        end=middle-1
    elif list_1[middle]<target:
        start=middle+1
print(index)

# linear search
list_1=[1,7,9,7,4,6,2]
target=7
for i in range(len(list_1)):
    if target == list_1[i]:
        print(i)
        break;

