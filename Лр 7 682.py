def get_combinations(digits):
    string_maps = {
        '1': 'abc', '2': 'def', '3': 'ghi',
        '4': 'jkl', '5': 'mno', '6': 'pqrs',
        '7': 'tuv', '8': 'wxy', '9': 'z'
    }

    if not digits:
        return []  # if there is no digits, return an empty list

    combinations = ['']  # creating an empty list to store results here

    for digit in digits:  # iterating by input numbers
        new_combinations = []  # a list that stores ingoing iteration results

        for prefix in combinations:  # iterating by letters that are already in combinations

            for char in string_maps[digit]:  # iterating by values of every digit(key)
                new_combinations.append(prefix + char)  # adding results to our one iteration list

        combinations = new_combinations  # adding finished iteration to our storage list

    return combinations  # return the list that stores all results


print(get_combinations(input(str("Enter your numbers:"))))  # converts input result to str to outputs it
