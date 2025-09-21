operator=input(" ENTER OPERATOR - + / % * : ")  #يتم التاكد من العمليه الحسابيه
num1=float(input(" ENTER THE 1ST NUMBER: "))     # ادخال الارقام من قبل المستخدم
num2=float(input(" ENTER THE 2ND NUMBER :"))
if operator =="+":
    result=num1+num2
elif operator =="-":
    result=num1-num2
elif operator =="*":
    result=num1*num2
elif  operator =="%":
    result=num1%num2
elif operator =="/":
    result=num1/num2
else:
    print(" TRAY A GAIN")




