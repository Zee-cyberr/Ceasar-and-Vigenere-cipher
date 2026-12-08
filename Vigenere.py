# ZAYD BOUALI

# Qst 1
def shift_char(c,shift):
    # ord() rend le caractere un nombre , modulo 26 garde le resultat
    return ((ord(c)-ord("A")+shift) % 26 + ord("#"))

# Qst 2 : convertit les lettres de la clé en décalages numériques
def get_key_shifts(key):
    shifts=''
    for i in key :
        shifts += (ord(i)-ord("A")) 
        return shifts

# Qst 3 : chiffre un message avec le chiffre de Vigenère.
def encrypt_vigenere_cipher(message, key):
    # Le resultat chifre est construit lettre par lettre.
    encrypted = ""
    # Parcourt les positions de toutes les lettres du message
    for i in range(len(message)):
        # Ajoute au message le décalage
        # i % len(key) recommence au début de la clé lorsqu'elle est terminée
        encrypted += chr((ord(message[i]) - ord("A") + ord(key[i % len(key)]) - ord("A")) % 26 + ord("A"))
    return encrypted

# Qst 4 : dechiffre un message en retirant les decalage de la cle
def decypt_caeser_cipher(encrypted_message,key):
    # Le résultat déchiffré est construit lettre par lettre.
    decrypted=""
    # Parcourt chaque position du texte chifre.
    for i in range(len(encrypted_message)):
        # Soustrait le decalage de la lettre de clé correspondante.
        # Le modulo 26 ramène le résultat dans l'alphabet.
        decrypted += chr(((ord(encrypted_message[i])-ord("A") - (ord(key[i % len(key)])-ord("A"))))%26 + ord("A"))
    return decrypted

# Expl avec KEY
print(decypt_caeser_cipher("KXRKGIKXBKAL",'KEY'))
print(encrypt_vigenere_cipher("ATTACKATDAWN","KEY"))