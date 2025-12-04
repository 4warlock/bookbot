import sys
from stats import word_counter, return_chars, sort_chars

def get_book_text(filepath):
    with open (filepath) as f:
        return(f.read())

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    #Get the book path from the command-line arguments
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    
    # Word count section
    print("----------- Word Count ----------")
    word_count = word_counter(book_text)
    print(f"Found {word_count} total words")
    
    # Character count section
    print("--------- Character Count -------")
    char_counts = return_chars(book_text)
    sorted_chars = sort_chars(char_counts)
    
    # Print only alphabetical characters
    for item in sorted_chars:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
    
    print("============= END ===============")


main()
