# ZAYD BOUALI

def encrypt_caeser_cipher(message,key):
    # initialise le text 
    encrypted=""
    for i in message:
        # decale les lettre majuscules 
        encrypted +=chr((ord(i) - ord("A") + key) % 26 + ord("A"))
    return encrypted

def decrypt_caeser_cipher(encrypted_message, key):
    # Initialise le texte qui contiendra le message déchiffré.
    decrypted = ""
    for i in encrypted_message:
        # Annule le décalage 
        decrypted += chr((ord(i) - ord("A") - key) % 26 + ord("A"))

    return decrypted
# test

message = "BONJOUR"
chiffre = encrypt_caeser_cipher(message, 1)
print(chiffre)  # CPOKPVS
print(decrypt_caeser_cipher(chiffre, 1))  # BONJOUR