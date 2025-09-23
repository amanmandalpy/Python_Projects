text = "Python is a programing language and Python is high level language"

words = text.split()

print(words)

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1

    else:
        frequency[word] = 1

print(frequency)


# Advanced way (using collections.Counter):

# from collections import Counter

# print(Counter(words))