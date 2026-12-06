def visitor_counter():
    total_visits = 0
    unique_users = set()
    results = []
    # creating a variable for total visits, a set to avoid counting old users as new ones, a list to show results

    while True:
        login = input()
        if login == "0":
            results.append("0")
            break
            # if login equals 0, the input is over
        total_visits += 1
        unique_users.add(login)
        results.append(f"{total_visits} {len(unique_users)}")

    print("\n".join(results))
    # increasing total visits by 1 with every iteration, inserting user to the set if new, printing the output


visitor_counter()

