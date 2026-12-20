from braille import *

#layer = 0

print("BBNA English Version.")
input("Press Enter to start the program.")

inputStr = 0

while inputStr == 0:
    print("Enter 1: Input text and display Braille dot positions.")
    #print("Enter 2: Input a chord and generate the musical scale.")
    print("Enter Space + X: Exit the program.")
    print("Enter 0: Repeat the instructions.")

    inputStr = input('Select an option to continue.')

if inputStr.lower() == ' x':
    print('Thank you for using BBNA - Braille Base Number Accessibility!')
else:
    while inputStr != ' x':
        inputStr = input("Enter the text to display its Braille dot positions.")

        if inputStr.lower() == ' x':
            print('Thank you for using BBNA - Braille Base Number Accessibility!')
        else:
            try:
                outputText = bbe.convert_text_to_braille_data(inputStr,6)
                print("Start of text:")
                print("")
                print(outputText)
                print("")
                print("End of text:")
            except:
                print('Sorry, this character or text is not registered in the system.')