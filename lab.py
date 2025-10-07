def add(*args):
    # If all arguments are numbers (int or float)
    if all(isinstance(arg, (int, float)) for arg in args):
        return sum(args)
    
    # If the first argument is a string, concatenate everything as string
    elif isinstance(args[0], str):
        return " ".join(str(arg) for arg in args)
    
    # If mixed types (numbers + strings)
    else:
        return " ".join(str(arg) for arg in args)


# Calling the function with given cases
print(add(10, 20))         # → 30
print(add(10, 20, 30))     # → 60
print(add(10.5, 20.1))     # → 30.6
print(add("Hello", 20))    # → "Hello 20"
