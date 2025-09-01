def count_words(text):
    words = []
    words = text.split()
    return len(words)

def count_letters(text):
    dict_of_letters = {}

    for letter in text:
        lower_case_letter = letter.lower()
        if lower_case_letter in dict_of_letters:
            dict_of_letters[lower_case_letter] += 1
        else:
            dict_of_letters[lower_case_letter] = 1


    return dict_of_letters
