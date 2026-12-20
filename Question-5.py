# File Handling in Python: Count Lines Not Starting with 'T'

with open("story.txt", "r") as file:
    count = 0
    for line in file:
        if line.strip() and line[0] != 'T':
            count += 1

print("Number of lines not starting with 'T':", count)
