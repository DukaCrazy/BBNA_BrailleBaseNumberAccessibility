from braille import *

#layer = 0

print("B B N A , versão em português.")

while inputStr != ' x':
    inputStr = input("Digite o texto")

    if inputStr.lower() == ' x':
        print('Obrigado por usar o B B N A - Braille Base Number Accessibility!')
    else:
        try:
            outputText = str(bbp.convert_text_to_braille_data(inputStr,6)).replace("-", " ").replace(",", " pi")
            print("Começo do texto:")
            print("")
            print(outputText)
            print("")
            print("Fim do texto:")
        except:
            print('Desculpe, essa letra ou esse texto não está cadastrado no sistema.')

            



