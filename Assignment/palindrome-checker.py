# Get input from user
word = input("Enter a word or phrase: ")

# Clean the string - lowercase and remove the spaces
cleaned_word = word.lower().replace(" ", "")

# Reverse the string by slicing it
reversed_word = cleaned_word[::-1]

# Compare and display result
if cleaned_word == reversed_word:
    print(f'"{word}" is a palindrome!')
else:
    print(f' "{word}" is not a palindrome.')