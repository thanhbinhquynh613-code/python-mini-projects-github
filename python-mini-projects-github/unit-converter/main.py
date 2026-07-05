from converter import km_to_miles, miles_to_km, celsius_to_fahrenheit, fahrenheit_to_celsius

print('Unit Converter')
print('1. Kilometers to Miles')
print('2. Miles to Kilometers')
print('3. Celsius to Fahrenheit')
print('4. Fahrenheit to Celsius')

choice = input('Choose an option: ')
value = float(input('Enter value: '))

if choice == '1':
    print(f'Result: {km_to_miles(value):.2f} miles')
elif choice == '2':
    print(f'Result: {miles_to_km(value):.2f} km')
elif choice == '3':
    print(f'Result: {celsius_to_fahrenheit(value):.2f} °F')
elif choice == '4':
    print(f'Result: {fahrenheit_to_celsius(value):.2f} °C')
else:
    print('Invalid option.')
