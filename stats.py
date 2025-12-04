def word_counter(book):
    counter = 0
    total_words = book.split()
    for f in total_words:
        counter += 1
    return (counter)

def return_chars(book):
    chars = {}
    lowercased =  book.lower()

    for char in lowercased: 
        if char in chars:
            chars[char] += 1
        else:
            chars[char] = 1

    return chars

def sort_chars(char_dict):
    char_list = []
    for char, count in char_dict.items():
        char_list.append({"char": char, "num": count})

    def sort_on(dict):
        return dict["num"]
    
    char_list.sort(key=sort_on, reverse=True)

    return char_list