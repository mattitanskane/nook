import django
import datetime as dt

from user import User
from character import Character

def main ():
    pass

    current_time = dt.datetime.now()

    login_message = "Welcome to the nook!"
    login_timestamp = current_time.strftime("%Y-%m-%d %H:%M:%S")
    daily_message = "Enjoy the summer!"

    welcome_message = "[{}]: {}".format(login_timestamp, login_message)
    message_divider = len(welcome_message) * "-"


    print(message_divider)
    print("Using django", django.get_version())
    print(message_divider)
    print(welcome_message)
    print(message_divider)
    print(daily_message)
    print(message_divider)
    print("\n")

    first_time_login = True

    if first_time_login:
        name = input("Name: \n")
        symbol = input("Symbol: \n")
        color = input("Color: \n")
        favourite_thing = input("Favourite thing: \n")

        user = User(name, login_timestamp)
        character = Character(name, symbol, color, favourite_thing)

        print("Hello", character)

        character_creation_done = input("Type \"Yes\" to load the world")

        if character_creation_done:
            pass
            # Save user to dbg
            # Save character to db 
            # Start game

if __name__ == "__main__":
    main()
