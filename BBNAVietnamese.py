from braille import *

#layer = 0

print("BBNA phiên bản tiếng Việt.")
input("Nhấn Enter để bắt đầu chương trình.")

inputStr = 0

while inputStr == 0:
    print("Nhập 1: Nhập văn bản và hiển thị vị trí các chấm Braille.")
    #print("Nhập 2: Nhập hợp âm và tạo thang âm.")
    print("Nhập dấu cách rồi đến X: Thoát chương trình.")
    print("Nhập 0: Hiển thị lại hướng dẫn.")

    inputStr = input('Chọn một tùy chọn để tiếp tục.')

if inputStr.lower() == ' x':
    print('Cảm ơn bạn đã sử dụng BBNA - Braille Base Number Accessibility!')
else:
    while inputStr != ' x':
        inputStr = input("Nhập văn bản bạn muốn hiển thị vị trí các chấm Braille.")

        if inputStr.lower() == ' x':
            print('Cảm ơn bạn đã sử dụng BBNA - Braille Base Number Accessibility!')
        else:
            try:
                outputText = bbv.convert_text_to_braille_data(inputStr,6)
                print("Bắt đầu văn bản:")
                print("")
                print(outputText)
                print("")
                print("Kết thúc văn bản:")
            except:
                print('Xin lỗi, ký tự hoặc văn bản này chưa được đăng ký trong hệ thống.')