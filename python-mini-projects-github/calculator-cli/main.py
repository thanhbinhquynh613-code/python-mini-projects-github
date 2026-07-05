from calculator import add, subtract, multiply, divide

a = float(input('First number: '))
b = float(input('Second number: '))

print('\nResults')
print('Add:', add(a, b))
print('Subtract:', subtract(a, b))
print('Multiply:', multiply(a, b))
print('Divide:', divide(a, b))
