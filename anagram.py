from collections import Counter

word1 = input('Введите первое слово: ')
word2 = input('Введите второе слово: ')

def is_anagram(word1, word2):
    return Counter(word1) == Counter(word2)

if is_anagram(word1, word2):
    print('Это анаграмма')
else:
    print('Это не анаграмма')