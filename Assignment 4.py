# Task: Read a file and handle errors gracefully

def read_file(filename):
    try:
        with open(filename, 'r') as file:
            print(f"Contents of '{filename}':\n")
            for line in file:
                print(line.strip())  # Removes trailing newline characters
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the function with the target file
read_file('sample.txt')



# Task 2: Write and Append Data to a File

def write_to_file(filename):
    user_input = input("Enter text to write to the file: ")
    with open(filename, 'w') as file:
        file.write(user_input + '\n')
    print(f"Written to '{filename}'.")

def append_to_file(filename):
    additional_input = input("Enter additional text to append: ")
    with open(filename, 'a') as file:
        file.write(additional_input + '\n')
    print(f"Appended to '{filename}'.")

def read_file(filename):
    print(f"\nFinal contents of '{filename}':\n")
    try:
        with open(filename, 'r') as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")

# File name
filename = 'output.txt'

# Execute the steps
write_to_file(filename)
append_to_file(filename)
read_file(filename)