from braille import *

#layer = 0

print("B B N A 日本語版。")

inputStr = 0

while inputStr != ' x':
    inputStr = input("テキスト入力")

    if inputStr.lower() == ' x':
        print('BBNA - Braille Base Number Accessibilityをご利用いただき、ありがとうございました！')
    else:
        try:
            outputText = str(bbp.convert_text_to_braille_data(inputStr,6)).replace("-", " ").replace(",", " ピ").replace("'", "")
            print("開始：")
            print("")
            print(outputText)
            print("")
            print("終了：")
        except:
            print('申し訳ありません。この文字またはテキストはシステムに登録されていません。')
            print('注意：このプログラムは漢字に対応していません。ひらがな、カタカナ、数字、句読点を使用して入力してください。')
            



