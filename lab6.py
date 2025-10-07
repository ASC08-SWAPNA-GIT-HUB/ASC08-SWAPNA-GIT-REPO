class ArrayStore:
    def __init__(self):
        self.numbers = []  # List to store integers

    # 1️⃣ Accept 10 integers and store them in a list
    def accept_numbers(self):
        print("Enter 10 integers:")
        for i in range(10):
            num = int(input(f"Enter number {i + 1}: "))
            self.numbers.append(num)

    # 2️⃣ Display all elements using while and for loops
    def display_elements(self):
        print("\nDisplay using for loop:")
        for n in self.numbers:
            print(n, end=" ")

        print("\n\nDisplay using while loop:")
        i = 0
        while i < len(self.numbers):
            print(self.numbers[i], end=" ")
            i += 1
        print()

    # 3️⃣ Sort the list in ascending order
    def sort_numbers(self):
        self.numbers.sort()
        print("\nSorted List (Ascending):", self.numbers)

    # 4️⃣ Accept a number and return how many times it appears
    def count_occurrences(self, num):
        count = self.numbers.count(num)
        print(f"\nThe number {num} appears {count} time(s).")
        return count

    # 5️⃣ Insert a number at a specific position
    def insert_number(self, num, pos):
        if pos < 0 or pos > len(self.numbers):
            print("\nInvalid position!")
        else:
            self.numbers.insert(pos, num)
            print(f"\nAfter inserting {num} at position {pos}: {self.numbers}")

    # 6️⃣ Return a new list containing only unique elements
    def get_unique_elements(self):
        unique_list = []
        for n in self.numbers:
            if n not in unique_list:
                unique_list.append(n)
        print("\nUnique Elements:", unique_list)
        return unique_list


# 🧪 --- Test Script ---
store = ArrayStore()

# Instead of user input, let’s simulate the list for demonstration
store.numbers = [9, 2, 2, 9, 10, 9, 5, 3, 2, 1]

print("Original List:", store.numbers)
store.display_elements()
store.sort_numbers()
store.count_occurrences(9)
store.insert_number(15, 3)
store.get_unique_elements()
