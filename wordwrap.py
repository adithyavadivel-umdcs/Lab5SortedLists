def word_wrap(input_file, output_file, line_width):
    # Read words from input file
    with open(input_file, 'r') as f:
        words = f.read().split()

    # Initialize variables
    lines = []
    current_line = []
    current_length = 0

    # Group words into lines
    for word in words:
        if current_length + len(word) + len(current_line) <= line_width:
            current_line.append(word)
            current_length += len(word)
        else:
            lines.append(current_line)
            current_line = [word]
            current_length = len(word)

    # Append the last line
    if current_line:
        lines.append(current_line)

    # Write the wrapped lines to the output file
    with open(output_file, 'w') as f:
        for line in lines:
            f.write(' '.join(line) + '\n')


def main():
    # Input from the user
    line_width = int(input("Enter the line width: "))
    input_file = input("Enter the input file name: ")
    output_file = input("Enter the output file name: ")

    # Call word_wrap function
    word_wrap(input_file, output_file, line_width)
    print("Text has been wrapped and saved to {} ".format(output_file))


if __name__ == "__main__":
    main()
