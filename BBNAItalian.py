from braille import *

#layer = 0

print("BBNA versione italiana.")
input("Premi Invio per avviare il programma.")

inputStr = 0

while inputStr == 0:
    print("Digita 1: Inserisci il testo e visualizza le posizioni dei punti Braille.")
    #print("Digita 2: Inserisci un accordo e genera la scala musicale.")
    print("Digita spazio seguito da X: Chiudi il programma.")
    print("Digita 0: Ripeti le istruzioni.")

    inputStr = input('Seleziona un\'opzione per continuare.')

if inputStr.lower() == ' x':
    print('Grazie per aver utilizzato BBNA - Braille Base Number Accessibility!')
else:
    while inputStr != ' x':
        inputStr = input("Inserisci il testo per visualizzare le posizioni dei punti Braille.")

        if inputStr.lower() == ' x':
            print('Grazie per aver utilizzato BBNA - Braille Base Number Accessibility!')
        else:
            try:
                outputText = bbi.convert_text_to_braille_data(inputStr,6)
                print("Inizio del testo:")
                print("")
                print(outputText)
                print("")
                print("Fine del testo:")
            except:
                print('Spiacenti, questo carattere o testo non è registrato nel sistema.')