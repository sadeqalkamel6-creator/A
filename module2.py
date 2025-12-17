#دالة تحسب المضروب باستخدام الجملة التكرارية 
def FactLoop(n):
    '''This Function finds the factorial of n using for loop'''
    reuslt = 1
    for a in range(1, n): reuslt *= a
    return reuslt 
#دالة تحسب المضروب باستخدام الدالة التعاودية
def FactRecursive(n):
    '''This Function finds the factorial of n recursivly'''
    if n == 1: # base cases
        return 1
    else:
        return n * FactRecursive(n - 1)
#دالة تحسب قيمة عنصر/حد من سلسلة فيبوناتشي عند عدد معين باستخدام الدالة التعادوية
def fibonacci(n):
    '''This Function finds the fibbonacci n-th item  '''
    if n in (0, 1): # base cases
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
#دالة تحسب كل الحدود/العناصر في سلسلة فيبوناتشي من 1 إلى عدد معين
def fiboItems(n):
    '''This Function is printed fibonacci Series items from 0 to n '''
    for i in range(1, n):
        j = i+1
        print(f'Item No({j}) = ',fibonacci(j), ', ')      
#دالة تطبع قيمة مضروب عدد مدخل باستخدام الطريقتين السابقتين
def MultipleFactorials(m):
    '''This Function is printed a comparision between factorial by loop and recursive function'''
    for i in range(1, m):
        print(f'FactLoop({i}) = ',      FactLoop(i), end =', ')
        print(f'FactRecursive({i}) = ', FactRecursive(i))
#دالة تقوم بطباعة حروف كلمة مدخلة بالحروف الكبيرة والصغيرة
def PrintLetters(s):
    '''This Function is printed the letters of s string'''        
    for x in s:
        print(x.upper(), ' = ', x.lower())

#دالة تختبر تعديل قيمة متغير معين بعد إدخاله للدالة
def UpdateAnArgument(x):
    x *= 5
    return x


