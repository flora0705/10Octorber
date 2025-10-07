#第一个元素与倒数第一个元素置换，第二个元素与倒数第二个元素置换
lst=[1,3,7,-23,34,0,23,2,9,7,79]
head=0
tail=len(lst)-1
while head<len(lst)/2:
    lst[head],lst[tail]=lst[tail],lst[head]
    head=head+1
    tail=tail-1
for i in lst:
    print(i,end=" ")