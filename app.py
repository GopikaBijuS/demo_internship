import sys
import tiktoken

try:
    filename = sys.argv[1]

    with open(filename, "r") as file:
        text = file.read()
except FileNotFoundError:
    print("File not found")

print("Barnch Hi hello")