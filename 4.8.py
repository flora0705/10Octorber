#计算阶乘1!+2!+...
k=eval(input("请输入阶乘值："))
sum1=0
for i in range(1,k+1):
    t=1
    for j in range(1,i+1):
        t=t*j
    sum1=sum1+t
print(sum1)