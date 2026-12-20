# Dictionary - Sort a Dictionary by Keys and Values

data = {
    'banana': 'yellow',
    'apple': 'red',
    'grape': 'purple',
    'cherry': 'crimson',
    'kiwi': 'green',
}

sorted_by_keys = dict(sorted(data.items()))
sorted_by_values = dict(sorted(data.items(), key=lambda item: item[1]))

print("Original Dictionary:", data)
print("Sorted by Keys:", sorted_by_keys)
print("Sorted by Values:", sorted_by_values)
