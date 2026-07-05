from bmi import calculate_bmi, get_category

weight = float(input('Weight (kg): '))
height = float(input('Height (m): '))

bmi = calculate_bmi(weight, height)

print(f'\nBMI: {bmi:.2f}')
print(f'Category: {get_category(bmi)}')
