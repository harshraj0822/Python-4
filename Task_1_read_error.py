
try:
    with open("sample.txt",'rt') as fh:
        print("Reading file content: ")
        for line in fh:
            print(line.strip())
except FileNotFoundError:
    print("Error: The file 'sample.txt' does not exist.")