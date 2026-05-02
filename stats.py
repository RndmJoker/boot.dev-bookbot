def get_book_text(file_path):
    with open(file_path) as file:
        return file.read()

def count_words(book_text):
    words = book_text.split()
    words_number = 0

    for word in words:
        words_number += 1

    return words_number

def count_char(book_text):
    chars = {}

    lower_text = book_text.lower()

    for char in lower_text:
        if char in chars:
            chars[char] += 1
        else:
            chars[char] = 1


    return chars

def sort_dic(chars):
    new_dic_list = []

    def sort_on(chars_list):
        return chars_list["num"]

    for char in chars:
        new_dic = {"char": char, "num": chars[char]}
        new_dic_list.append(new_dic)

    new_dic_list.sort(reverse=True, key=sort_on)
    return new_dic_list