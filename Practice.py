# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print('*'*i)
#     i=i+1


# num=5
# for i in range(num+1):
#     print('*'*i)    

# num=6
# for i in range(num):
#     print(" "*(num-i-1),'*'*i)    


# num=5
# for i in range(num):
#     print(" "*(num-i-1),'*'*(2*i+1))    

n=int(input("enter any number"))
for i in range(n):
    print(" "*(n-i-1),'*'*(2*i+1))