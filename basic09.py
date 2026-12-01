var1 = 100
if (var1 ==100) : print("值為100")
print("good bye")

pw = input("請輸入密碼:")
if (pw == 1234):     #型態問題，此時type為字串   step1: print(type(pw))  step2: if (pw == '1234') 
    print("welcome")
else:
    print("Error")    