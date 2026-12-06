def add_tags(tag, word):
    return f"<{tag}>{word}</{tag}>"  # returning output


input_tag = input("Your tag:")
input_word = input("Your word:")
print(add_tags(input_tag, input_word))
