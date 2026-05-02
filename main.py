from stats import get_book_text, count_words, count_char, sort_dic
import sys

def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    words_number = count_words(book_text)
    chars = count_char(book_text)
    sortet_chars = sort_dic(chars)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {words_number} total words")
    print("--------- Character Count -------")
    for char in sortet_chars:
        if char["char"].isalpha() == True:
            print(f"{char["char"]}: {char["num"]}")
    print("============= END ===============")

    

    


main()


