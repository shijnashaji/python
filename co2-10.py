numbers = [-3, 0, 4, -1, 7, 2]
positive = [n for n in numbers if n > 0]
squares = [n* n for n in numbers]
word = "Hello"
vowels = "aeiouAEIOU"
vowels_in_word = [ch for ch in word if ch in vowels]
ord_values = [ord(ch) for ch in word]
print("Positive:", positive)
print("Squares:", squares)
print("Vowels:", vowels_in_word)
print("Ordinal values:", ord_values)
