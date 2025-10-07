def word_count(sentence):
    # Split the string into words using space as separator
    words = sentence.split()
    return len(words)


# --- Test the function ---
text = "Sum of 12 and 20 is 32"
print("Input:", text)
print("Word Count:", word_count(text))
