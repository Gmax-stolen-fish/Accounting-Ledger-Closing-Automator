import json
import os
import datetime as dt

def journal():
    os.system("cls")
    running = True
    while running:
        dr_input = input("Enter Dr Name: ")
        dr_amount = float(input("Amount: "))
        cr_input = input("Enter Cr Name: ")
        cr_amount = float(input("Amount: "))

        if dr_amount == cr_amount:
            time = dt.datetime.now()
            journal_hashmap = {
                    "Date": time.strftime("%d-%m-%Y at %H:%M:%S %p"),
                    "Debit Account": dr_input,
                    "Debit Amount": dr_amount,
                    "Credit Account": cr_input,
                    "Credit Amount": cr_amount
            }
        else:
            print("ERROR: the dr amount is not equal the cr amount")
            continue # jump back to the top of while loop

        quit = input("Quite (y/n) ")
        if quit.lower() == "y":
            running = False
        else:
            os.system("cls")
            running = True


        try:
            with open("Journal.json", 'r') as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            data = {"journal": []}

        data["journal"].append(journal_hashmap)

        with open("Journal.json", "w") as f:
            json.dump(data, f, indent=2)

journal()