from data.board_data import board
from functions.raice_dice import dice
from functions.amont_dice import total_dice
from functions.index_board import index
from validations.input_start import start_game
from functions.checker_price import checker
from functions.checker_price_plyer_two import checker_pley_two
from functions.field_nest_builder import field_builder
from functions.two_hundred import adds_two_hundred


amont_ply = 1500
def game_ply():
    
    name_one= input("enter a name plyer : ")
    name_two= input("enter a name plyer : ")
    plyer_one = {"name": name_one,"amont": amont_ply}
    plyer_two = {"name": name_two,"amont": amont_ply}
    
    while True:
        print(f"""
        === Monopoly ===
        plyer_one : {plyer_one}
        plyer_two : {plyer_two}
        """)
        start = start_game()#שואל אם רוצה להתחי לשחק
        
        
        if start == "n":
            print("You have successfully exited the game.")
            break

        elif start == "y":#פה המשחק מתחיל
            rolling_dice = dice()#יוצר שני קוביות ומחזיר את תוצאת הקוביות
            All_cubes = total_dice(rolling_dice)#מחשב את סכום הקוביות 

        board_location = index(board,All_cubes) #מחזיר את המילון של האינדקס
        adds_two_hundred(board,board_location,amont_ply)#מקבלת מילון ואת המילון שמצא ומוסיך 200
        print(f"Your dice :{rolling_dice} ,  Your location : {board_location["name"]}")#מדפיס את הקוביות שיצאו ואת האינדקס


        status = checker(board_location,plyer_one,plyer_two)#הפונקצייה בודקת סוג נכס אם פנןי ןהאם רוצה ליקנות ומחזירה מחיר או none
        
        purchase = field_builder(board_location,status,amont_ply,plyer_one)#בןדק אם יש מספיק כסף אם כן קונה
        if type(purchase)== type(9):
            list_gema = {'':plyer_one["name"],"bord":rolling_dice,"amont":purchase}
            print(list_gema)
            
        if purchase == None: 
            break
        else:

            print("Second Player's Turn")
            
            rolling_dice = dice()#יוצר שני קוביות ומחזיר את תוצאת הקוביות
            All_cubes = total_dice(rolling_dice)#מחשב את סכום הקוביות 

            board_location = index(board,All_cubes) #מחזיר את המילון של האינדקס
            adds_two_hundred(board,board_location,amont_ply)#מקבלת מילון ואת המילון שמצא ומוסיך 200
            print(f"Your dice :{rolling_dice}   Your location : {board_location["name"]}")
            status = checker_pley_two(board_location,plyer_one,plyer_two)#הפונקצייה בודקת סוג נכס אם פנןי ןהאם רוצה ליקנות ומחזירה מחיר או none
                    
            purchase = field_builder(board_location,status,amont_ply,plyer_one)#בןדק אם יש מספיק כסף אם כן קונה
            if type(purchase)== type(9):
                list_gema = {"":plyer_one,"bord":rolling_dice,"amont":purchase}
            
            print(f"""
            === You are bankrupt ===
            plyer_one : {list_gema}
            plyer_two : {plyer_two}
            Your dice :{rolling_dice}
            The game is over you lost.
            """)
            if purchase == None: 
                break