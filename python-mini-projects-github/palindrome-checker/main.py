from palindrome import is_palindrome

text = input('Enter text: ')

if is_palindrome(text):
    print('This is a palindrome.')
else:
    print('This is not a palindrome.')
