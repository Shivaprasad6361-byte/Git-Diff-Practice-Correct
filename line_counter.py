import sys

filename = sys.argv[1]

with open(filename, "r") as file:
    lines = file.readlines()

print("Number of lines:", len(lines))
