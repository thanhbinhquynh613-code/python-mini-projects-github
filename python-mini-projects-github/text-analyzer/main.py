from analyzer import count_words, count_characters, count_sentences

text = input('Enter text: ')

print('\nText Analysis')
print(f'Words: {count_words(text)}')
print(f'Characters: {count_characters(text)}')
print(f'Sentences: {count_sentences(text)}')
