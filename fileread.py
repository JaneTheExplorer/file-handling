
def modify_file_content(input_filename, output_filename):
    """
    Reads a file and writes a modified version to a new file.
    Converts text to uppercase.
    """
    try:
        # Read the input file
        with open(input_filename, 'r') as input_file:
            content = input_file.read()
        
        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()
        
        # Write to the output file
        with open(output_filename, 'w') as output_file:
            output_file.write(modified_content)
        
        print(f" Success! Modified content written to '{output_filename}'")
    except FileNotFoundError:
        print(f" Error: The file '{input_filename}' was not found.")
   


modify_file_content("input.txt", "output.txt")