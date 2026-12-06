def words_to_dict(phrase: str):
    local_list = phrase.split()  # creating a list from input
    dictionary = {}  # creating an empty dictionary

    for el in local_list:  # iterating by elements of local list
        if el in dictionary:
            dictionary[el] += 1  # checking if an element is in dict and if true adds 1 to key
        else:
            dictionary[el] = 1  # checking if an element is in dict and if false the key stays as 1
    return dictionary


text = input("Enter your phrase:")
print(words_to_dict(text))
