import sys

print("Script name:", sys.argv[0])

if len(sys.argv) > 6:
    print("Sixth argument:", sys.argv[6])
else:
    print("No sixth argument provided.")

for arg in sys.argv[1:]:
    print("Argument:", arg)

if len(sys.argv) > 1:
    print("Arguments passed:", sys.argv[1:])
else:
    print("No arguments passed.")
