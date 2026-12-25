import sys

filename = sys.argv[1]

def print_file_content():
    with open(filename, "r") as file:
        print(file.read())

print_file_content()

with open(filename, "r") as file:
    lines = file.readlines()

print("Number of lines:", len(lines))
