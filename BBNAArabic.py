from braille import *

#layer = 0

print("BBNA - النسخة العربية")
input("اضغط على مفتاح Enter لبدء البرنامج.")

inputStr = 0

while inputStr == 0:
    print("أدخل 1: إدخال النص وعرض مواقع نقاط برايل.")
    #print("أدخل 2: إدخال الوتر الموسيقي وإنشاء السلم الموسيقي.")
    print("أدخل مسافة ثم X: إغلاق البرنامج.")
    print("أدخل 0: إعادة عرض التعليمات.")

    inputStr = input('اختر خيارًا للمتابعة.')

if inputStr.lower() == ' x':
    print('شكرًا لاستخدامك BBNA - Braille Base Number Accessibility!')
else:
    while inputStr != ' x':
        inputStr = input("أدخل النص الذي تريد عرض مواقع نقاط برايل الخاصة به.")

        if inputStr.lower() == ' x':
            print('شكرًا لاستخدامك BBNA - Braille Base Number Accessibility!')
        else:
            try:
                outputText = bba.convert_text_to_braille_data(inputStr,6)
                print("بداية النص:")
                print("")
                print(outputText)
                print("")
                print("نهاية النص:")
            except:
                print('عذرًا، هذا الحرف أو النص غير مسجل في النظام.')