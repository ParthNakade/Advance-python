def count_characters(text):
    frequency = {}

    # Count alphabetic characters
    for char in text.lower():
        if char.isalpha():
            if char in frequency:
                frequency[char] += 1
            else:
                frequency[char] = 1

    # Return dictionary with keys in alphabetical order
    sorted_frequency = {}
    for key in sorted(frequency):
        sorted_frequency[key] = frequency[key]

    return sorted_frequency


# Example
text = "Hello World 123!!"
print(count_characters(text))