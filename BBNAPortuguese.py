from braille import *

#layer = 0

print("Esse é o BBNA , versão em português.")
input("Pressione qualquer tecla para iniciar o programa.")

inputStr = 0

while inputStr == 0:
    print("Digite 1: Inserir o texto e gerar a posição da pontuação braille.")
    #print("Digite 2: Inserir a cifra e gerar a escala musical.")
    print("Digite espaço X: Fechar o programa.")
    print("Digite 0: Repetir a instrução.")

    inputStr = input('Digite a opção para avançar.')

if inputStr.lower() == ' x':
    print('Obrigado por usar o BBNA - Braille Base Number Accessibility!')
else:
    while inputStr != ' x':
        inputStr = input("Digite o texto que deseja gerar a posição da pontuação braille.")

        if inputStr.lower() == ' x':
            print('Obrigado por usar o BBNA - Braille Base Number Accessibility!')
        else:
            try:
                outputText = bbp.convert_text_to_braille_data(inputStr,6)
                print("Começo do texto:")
                print("")
                print(outputText)
                print("")
                print("Fim do texto:")
            except:
                print('Desculpe, essa letra ou esse texto não está cadastrado no sistema.')
            



