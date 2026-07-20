import random

grossbuchstaben = ["A", "B", "C", "D", "E"]
kleinbuchstaben = ["a", "b", "c", "d", "e"]
zahlen = ["1", "2", "3", "4", "5"]
sonderzeichen = ["!", "@", "#", "$", "%", "&", "?"]

zeichen = grossbuchstaben + kleinbuchstaben + zahlen + sonderzeichen

passwortlaenge = inputInt("Wie lange soll das Passwort sein?")
passwort = ""

repeat(passwortlaenge):
    buchstabe = random.choice(zeichen)
    passwort += buchstabe

print(passwort)