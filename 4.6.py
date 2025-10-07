#计算1！+2！+3！+4！+5！#
def factorial(n):
    t=1
    for i in range(1,n+1):
        t=t*i
    return t
k=6
sum=0
for i in range(1,k):
    sum=sum+factorial(i)
print("结果是：",sum)