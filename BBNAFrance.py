from braille import *

#layer = 0

print("BBNA version française.")
input("Appuyez sur Entrée pour démarrer le programme.")

inputStr = 0

while inputStr == 0:
    print("Tapez 1 : Saisir un texte et afficher la position des points Braille.")
    #print("Tapez 2 : Saisir un accord et générer la gamme musicale.")
    print("Tapez Espace suivi de X : Quitter le programme.")
    print("Tapez 0 : Répéter les instructions.")

    inputStr = input('Sélectionnez une option pour continuer.')

if inputStr.lower() == ' x':
    print('Merci d\'avoir utilisé BBNA - Braille Base Number Accessibility !')
else:
    while inputStr != ' x':
        inputStr = input("Saisissez le texte dont vous souhaitez afficher la position des points Braille.")

        if inputStr.lower() == ' x':
            print('Merci d\'avoir utilisé BBNA - Braille Base Number Accessibility !')
        else:
            try:
                outputText = bbf.convert_text_to_braille_data(inputStr,6)
                print("Début du texte :")
                print("")
                print(outputText)
                print("")
                print("Fin du texte :")
            except:
                print('Désolé, ce caractère ou ce texte n\'est pas enregistré dans le système.')