month=eval(input("Enter the month: "))
days=0
if(month==1 or month==3 or month==5 or month==7 or month==8 or month==10 or month==12):
    days=31
elif(month==4 or month==6 or month==9 or month==11 or month==12) :
    days=30
else:
    days=28
print("{}月份的天数是{}".format(month,days))