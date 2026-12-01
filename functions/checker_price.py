def checker(board_location,plyer_one,plyer_two):
    if board_location["type"]=="property" :
        if board_location["owner"] == None:
            buy = input(f"Do you want to buy the land The price is : {board_location["name"],board_location["price"]} y/n : ")
            if buy == "n":
                return None
            if buy == "y":
                return board_location["price"]
        elif board_location["owner"] ==  plyer_one["name"]:
            return None
        elif board_location["owner"] ==  plyer_two["name"]:
            return board_location["rent"]
            
    elif board_location["type"]=="tax":
        return board_location["amount"]
    else:
        return None

        