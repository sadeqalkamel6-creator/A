#استدعاء الوحدة البرمجية في ملف آخر ثم وضع اسم مستعار لها 
#يستخدم الاسم المستعار من أجل استدعاء الوال الموجودة في تلك الوحدة البرمجية:الموديل2
import module2 as md
#وظيفة الحلقة التالية، عمل جملة تكرارية لتكرار الادخال 
#لقيم (القائمة المعروضة) ، بشكل مستمر، حتى يتم ادخال رقم مختلف
while True:
    print('====================')
    print('1. Fibonacci n Items')
    print('2. Factorials using Loop in a Function.')
    print('3. Factorials using Recursive Function.')
    print('4. Printing Letters Of a word in two cases')
    print('5. Test If the Arg val is changed in the function or not.')
    choice = input("Input choice number, 0 for exit!")
    if choice == 0:  break
    elif choice == '1':
        val = int(input('\nEnter a Number to Find Its Fibonatcci Series items.'))
        # عرض تعليمات الدالة التي تحسب سلسلة فيبوناتشي حتى قيمة معينة، ثم استدعاء الدالة نفسها
        help(md.fiboItems)
        md.fiboItems(val)
    elif choice == '2':
        val = int(input('\n2. Enter a Number to Find Its Factorial.'))
        # عرض تعليمات الدالة التي تحسب مضروب الأعداد من 1 إلى عدد معين. بطريقتين مختلفتين، ثم استدعاء هذه الدالة 
        help(md.FactLoop)
        print('\n', md.FactLoop(val))
    elif choice == '3':
        val = int(input('\n3. Enter a Number to Find Its Factorial.'))
        # عرض تعليمات الدالة التي تحسب مضروب الأعداد من 1 إلى عدد معين. بطريقتين مختلفتين، ثم استدعاء هذه الدالة 
        help(md.FactRecursive)
        print('\n', md.FactRecursive(val))
    elif choice == '4':
        EnWord = input('\nEnter an English string to split it to characters.')
        #تعليمات واستدعاء دالة طباعة حروف كلمة معينة بشكل منفصل مرة كبيرة ومرة صغيرة
        help(md.PrintLetters)
        md.PrintLetters(EnWord)
    elif choice == '5':
        val = int(input('\nEtner a number to test. '))                
        print('\n','The returned val is ', md.UpdateAnArgument(val))
        print('The origon value is: ', val)
    else: break
'''
في هذا الموديول: "الوحدة البرمجية التي إسمها موضح أعلاه"ا
قمنا باستدعاء خمسة دوال مكتوبة في وحدة برمجية أخرى
'''
