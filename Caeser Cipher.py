import os
my_string = "abcdefghijklmnopqrstuvwxyz"
all_files = os.listdir("./")
all_txt = [file for file in all_files if os.path.isfile(os.path.join("./", file)) and file.endswith(".txt")]
print(f"All files: {all_txt}")
while True:
    print("\n")
    Decipher_what = input("What do you want to decipher: ")
    if Decipher_what == "q" or Decipher_what == "Q":
        break
    if os.path.exists(Decipher_what):
        Deciphering = open(Decipher_what, "r")
        cipher_numb = int(Deciphering.readlines(1)[0].strip())
        Cipher_text = Deciphering.readlines(3)[0].strip()
        Deciphering.close()
        print(f"The shift is {cipher_numb} and the text to be deciphered is {Cipher_text}.")
        for char in Cipher_text:
            if char == " ":
                print(" ", end = "")
            elif char == "." or char == "!" or char == "?" or char == ",":
                print(char, end = "")
            else:
                index = my_string.find(char)
                deciphered_index = index - cipher_numb
                deciphered_char = my_string[deciphered_index]
                print(deciphered_char, end = "")
    else:
        print("That file does not exist!")