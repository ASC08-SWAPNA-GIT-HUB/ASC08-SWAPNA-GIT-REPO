# Define a sample text
text = "  Hello World from Python  "

print("Original text:", repr(text))  # repr() shows spaces clearly

# 1️⃣ Indexing
print("\n1. Indexing (text[0]):", text[0])  # First character (space)
print("   Indexing (text[2]):", text[2])    # 'H'

# 2️⃣ Membership test ('word' in text)
print("\n2. Membership test ('World' in text):", 'World' in text)
print("   Membership test ('Java' in text):", 'Java' in text)

# 3️⃣ len(text)
print("\n3. Length of text:", len(text))

# 4️⃣ find()
print("\n4. find('Python'):", text.find('Python'))   # Returns starting index
print("   find('Java'):", text.find('Java'))         # Returns -1 if not found

# 5️⃣ Equality (==)
text1 = "Hello"
text2 = "Hello"
print("\n5. Equality (==):", text1 == text2)

# 6️⃣ Case-insensitive equality
text3 = "hello"
print("   Case-insensitive equality:", text1.lower() == text3.lower())

# 7️⃣ join()
words = ['Python', 'is', 'fun']
print("\n7. join():", " ".join(words))  # Joins list into one string

# 8️⃣ rfind()
print("\n8. rfind('o'):", text.rfind('o'))  # Finds last occurrence of 'o'

# 9️⃣ Slicing (text[start:end])
print("\n9. Slicing (text[2:13]):", text[2:13])  # Extract part of string

# 🔟 lower()
print("\n10. lower():", text.lower())

# 11️⃣ upper()
print("\n11. upper():", text.upper())

# 12️⃣ strip()
print("\n12. strip():", repr(text.strip()))  # Removes leading/trailing spaces
