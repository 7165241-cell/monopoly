def  field_builder(board_location,status,amont_ply,plyer_one):
    if status != None:
        if amont_ply < status:
            return None
        elif amont_ply >= status:
            amont_ply -= status
            amont_plyer = amont_ply
            board_location["owner"] = plyer_one["name"]
            print(f"The charge was processed successfully . Your balance : {amont_plyer}")
            return amont_plyer

