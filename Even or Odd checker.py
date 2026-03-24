def even_or_odd():
    while True:  
        try:
            print("\n---This is an even or odd number checker program.---")
            user_input = input("Enter an integer or multiple integers separated by a ',' each time. Type \"break\" to exit: ")
            
            if user_input.lower() == "break":
                print("Exiting...")
                break
            
            clean_input = user_input.split(",")

            for items in clean_input:
                    
                integer = int(items)

                if integer % 2 == 0 and integer == 0:
                    print(f"{integer} is zero and even.")
                elif integer % 2 == 0 and integer > 0:
                    print(f"{integer} is positive and even.") 
                elif integer % 2 != 0 and integer > 0:
                    print(f"{integer} is positive and odd.") 
                elif integer % 2 != 0 and integer < 0:
                    print(f"{integer} is negative and odd.") 
                elif integer % 2 == 0 and integer < 0:
                    print(f"{integer} is negative and even.") 
        except ValueError:
            print("Please enter a valid number.")
            continue

even_or_odd()