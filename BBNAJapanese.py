from braille import *

#layer = 0

print("BBNA日本語版。")
input("開始するにはEnterキーを押してください。")

inputStr = 0

while inputStr == 0:
    print("1：テキストを入力して、点字の点の位置を表示します。")
    #print("2：コードを入力して、音階を表示します。")
    print("スペース＋X：プログラムを終了します。")
    print("0：操作説明をもう一度表示します。")

    inputStr = input('続行するには、オプションを選択してください。')

if inputStr.lower() == ' x':
    print('BBNA - Braille Base Number Accessibilityをご利用いただき、ありがとうございました！')
else:
    while inputStr != ' x':
        inputStr = input("点字の点の位置を表示するテキストを入力してください。")

        if inputStr.lower() == ' x':
            print('BBNA - Braille Base Number Accessibilityをご利用いただき、ありがとうございました！')
        else:
            try:
                outputText = bbp.convert_text_to_braille_data(inputStr,6)
                print("テキストの開始：")
                print("")
                print(outputText)
                print("")
                print("テキストの終了：")
            except:
                print('申し訳ありません。この文字またはテキストはシステムに登録されていません。')
                print('注意：このプログラムは漢字に対応していません。ひらがな、カタカナ、数字、句読点を使用して入力してください。')
            



