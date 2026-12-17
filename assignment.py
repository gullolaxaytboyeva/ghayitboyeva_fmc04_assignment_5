import json
from math import ceil

def parse_line(line):
    line = line.strip("\n")
    parts = line.split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")

    colour = parts[0].strip().lower()
    litres = parts[1].strip()

    if not litres.isdigit():
        raise ValueError("litres must be a whole number")


    litres_int = int(litres)

    if litres_int < 1 or litres_int > 100:
        raise ValueError("litres must be from 1 to 100")

    row_entry = (colour, litres_int)
    return row_entry

def vans_needed(litres):
    return ceil(litres / 30)


def load_totals(filename):
    try:
        with open(filename, "r") as file:
            totals_map = json.load(file)
            return totals_map
    except FileNotFoundError:
        return {}

totals = load_totals("totals.json")

lines = []
found = True

try:
    with open("today.csv", "r") as file2:
        file2.readline()
        for line in file2:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False


if found:
    accepted = 0
    rejected = 0
    today_litres = 0
    errors = []


    num_line = 1
    for line in lines:
        num_line += 1
        if line.strip() == "":
            continue

        try: 
            colour, litres_int = parse_line(line)
            totals[colour] = totals.get(colour, 0) + litres_int
            today_litres += litres_int
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {num_line}: {error}")

with open("errors.text", "w") as file3:
    for err in errors:
        file3.write(err + "\n")

with open("totals.json", "w") as file4:
    json.dump(totals, file4, indent=2)

with open("history.text", "a") as file5:
    file5.write(f"{accepted} accepted {rejected} rejected, {today_litres} litres_int\n")


print(f"Accepted orders: {accepted}")
print(f"Rejected orders: {rejected}")
print(f"Litres today: {today_litres}")
print(f"Vans needed: {vans_needed(today_litres)}")


if len(totals) == 0:
    print("Totals: none")
else:
    print("Totals: ")
    top_colour = ""
    top_litres = -1
    for colour, amount in totals.items():
        print(f"{colour}: {amount}")
        if amount > top_litres:
            top_litres = amount
            top_colour = colour


print(f"Top colour: {top_colour} ({top_litres} litres)")