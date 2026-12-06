def set_imitator():
    local_list = list(map(int, input("Enter your Number(int only):").split()))  # creating a starting list
    final_result = set()  # creating a set to remove similar objects
    for el in local_list:
        final_result.add(el)  # adding elements from list to a set
    final_list = list(final_result)  # converting our set back to list
    return print(sorted(final_list))  # function returns us sorted list


set_imitator()
