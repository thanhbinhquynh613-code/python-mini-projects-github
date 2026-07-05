from dice import roll_multiple

count = int(input('How many dice do you want to roll? '))
results = roll_multiple(count)

print('\nResults:')
for index, value in enumerate(results, start=1):
    print(f'Dice {index}: {value}')

print(f'Total: {sum(results)}')
