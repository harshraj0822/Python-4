text = input("Enter text to write into the file: ")

with open("output.txt", "w") as file:
    file.write(text + "\n")
    print("Data successfully written to output.txt.\n")

more_text = input("Enter additional text to append into the file: ")

with open("output.txt", "a") as file:
    file.write(more_text + "\n")
    print("Data successfully appended.")

print("\nFinal content of output.txt:")

with open("output.txt", "r") as file:
    for line in file:
        print(line.strip())