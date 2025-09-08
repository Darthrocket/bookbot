from stats import count_words, count_letters, sort_dict
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv)<2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    filepath = sys.argv[1]
    text = get_book_text(filepath)
    num_words = count_words(text)
    sorted_letter_dict={}
    print(f"{num_words} words found in the document")
    letters_dict = count_letters(text)
    sorted_letter_dict = sort_dict(letters_dict)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for letter in sorted_letter_dict:
        print(letter["char"] +":" , letter["num"])
    print("============= END ===============")

main()
