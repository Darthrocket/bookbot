def count_words(text):
    words = []
    words = text.split()
    return len(words)

def count_letters(text):
    dict_of_letters = {}

    for letter in text:
        lower_case_letter = letter.lower()
        if lower_case_letter.isalpha():
            if lower_case_letter in dict_of_letters:
                dict_of_letters[lower_case_letter]["num"] += 1
            else:
                dict_of_letters[lower_case_letter] = {
                "char": lower_case_letter,
                "num": 1
                }
    return dict_of_letters

def sort_dict(dict_to_sort):
    dict_as_list = list(dict_to_sort.values())
    dict_as_list.sort(reverse=True, key=sort_on)
    return dict_as_list

def sort_on(dict_as_list):
    return dict_as_list["num"]

