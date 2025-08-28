def read_file_with_error_handling():
    """
    Asks user for a filename and handles errors.
    """
    while True:
        filename = input("Enter the filename to read (or 'end' to exit): ").strip()
        
        if filename.lower() == 'end':
            print("go")
            break
        
        if not filename:
            print("Please enter a filename.")
            continue
        
        try:
            # Try to open and read the file
            with open(filename, 'r') as file:
                content = file.read()
            
            print(f"\nContent'{filename}':")
            print("=" * 10)
            print(content)
            print("=" * 10)
            break
            
        except FileNotFoundError:
            print(f"Error: The file '{filename}' does not exist.")
    
        except UnicodeDecodeError:
            print(f"Error: Cannot read '{filename}'")
        
       
        #  if user wants to try again
        try_again = input("\n Try a different filename? (yes/no): ").lower()
        if try_again not in ['yes', 'y']:
            print("go")
            break