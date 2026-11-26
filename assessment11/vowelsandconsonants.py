def count_letters(text):
      
    count_vowel = 0
    count_consonant = 0
    for ch in text.lower():
        if ch >= "a" and ch <= "z":
            vowels = "aeiou"
            if ch in vowels:
                count_vowel += 1
            else:
                count_consonant += 1

    return (count_vowel, count_consonant)

# def count_letters(text):
#     count_vowel = 0
#     count_consonant = 0

#     letters = {}

#     for ch in text.lower():
#         if ch in letters:
#             letters[ch] += 1
#         if ch >= "a" and ch <= "z":
#             vowels = "aeiou"
#             if ch in vowels:
#                 count_vowel = sum(letters[ch])
#             else:
#                 count_consonant = sum(letters[ch])
#     return (count_vowel, count_consonant)

print(count_letters("Hello, World 123"))
print(count_letters("AEIOU"))
print(count_letters("rhythm"))
print(count_letters(""))