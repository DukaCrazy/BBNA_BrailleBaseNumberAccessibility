from braille import *

#layer = 0

print("BBNA 한국어 버전")
input("프로그램을 시작하려면 Enter 키를 누르세요.")

inputStr = 0

while inputStr == 0:
    print("1 입력: 텍스트를 입력하고 점자의 점 위치를 표시합니다.")
    #print("2 입력: 코드를 입력하고 음계를 생성합니다.")
    print("공백 다음에 X 입력: 프로그램을 종료합니다.")
    print("0 입력: 안내를 다시 표시합니다.")

    inputStr = input('계속하려면 옵션을 선택하세요.')

if inputStr.lower() == ' x':
    print('BBNA - Braille Base Number Accessibility를 이용해 주셔서 감사합니다!')
else:
    while inputStr != ' x':
        inputStr = input("점자의 점 위치를 표시할 텍스트를 입력하세요.")

        if inputStr.lower() == ' x':
            print('BBNA - Braille Base Number Accessibility를 이용해 주셔서 감사합니다!')
        else:
            try:
                outputText = bbk.convert_text_to_braille_data(inputStr,6)
                print("텍스트 시작:")
                print("")
                print(outputText)
                print("")
                print("텍스트 끝:")
            except:
                print('죄송합니다. 이 문자 또는 텍스트는 시스템에 등록되어 있지 않습니다.')