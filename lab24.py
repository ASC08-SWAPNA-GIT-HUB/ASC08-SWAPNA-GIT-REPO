def print_digits_in_words(number):
    words = ["zero", "one", "two", "three", "four",
             "five", "six", "seven", "eight", "nine"]
    
    print(f"Digits in words for {number}:")
    for digit in str(number):
        print(words[int(digit)])
print_digits_in_words(325)
