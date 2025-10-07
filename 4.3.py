flag=eval(input("有会员卡输入1："))
books=eval(input("请输入购入书的数量"))
prices=eval(input("请输入每本书的单价"))
if flag==1:
    if books>=5:
        actualprice = books * prices * 0.75
    if books<5:
        actualprice = books * prices * 0.85
else:
    if books>=5:
        actualprice = books * prices * 0.85
    if books<5:
        actualprice = books * prices * 0.95
print("你实付的金额是",actualprice)



