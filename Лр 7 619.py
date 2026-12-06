def vowel_check(letter):
    if letter.isalpha():  # checking if it is letter
        return letter.lower() in "aeiouy"  # returning a vowel
    return


le = input("Enter a letter:")
print(vowel_check(le))
