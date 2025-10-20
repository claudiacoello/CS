uppercase = " "
even_positions = " "
no_vowels = " "
num_digits = 0
vowels_position = " "

text = input("Write your text: ")

for character in text:

    if character.isupper():
        uppercase += character
    
    if text.index(character) % 2 != 0:
        even_positions += character

#    if character != ( "a" or "e" or "i" or "o" or "u" ): // ("a" or "b" or "c"...) evaluates to "a" —- or returns the first truthy value

    if character not in "aeiouAEIOU":
        no_vowels += character

    


print("Your text with only letters in uppercase: " + uppercase)
print("Your text with letters in even positions: " + even_positions)
print("Your text without vowels is: " + no_vowels)