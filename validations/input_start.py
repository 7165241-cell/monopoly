def start_game():
    try:
        stert = input("Should I start the game y/n : ")
        if stert in {"n","y"}:
            return stert
    except ValueError:
        print("Please enter y/n : ")