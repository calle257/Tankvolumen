import math
tank_data = {"tank_length": 0, "diameter": 0, "contents": 0, "fill_level": 0, "condition": 0}

def entry_int(text):
    while True:
        try:
            return int(input(text))
        except ValueError:
            print("Versuchs nochmal, gebe eine ganze Zahl ein!")

def entry_float(text):
    while True:
        try:
            return float(input(text))
        except ValueError:
            print("Versuchs nochmal, gebe eine Dezimalzahl ein!")

def entry_string(text):
    while True:
        value = input(text).strip()
        if value:
            return value
        else:
            print("Versuchs nochmal, gebe einen gültigen Text ein!")

def create_tank(tanklength, diameter, contents, fill_level):
    tank_data["tank_length"] = tanklength
    tank_data["diameter"] = diameter
    tank_data["contents"] = contents
    tank_data["fill_level"] = fill_level

    if fill_level == 0:
        condition = 0
    else:
        condition = 1

    tank_data["condition"] = condition

def check_is_empty():
    if tank_data["condition"] == 0:
        print("Der Tank ist leer.")

def volume_of_tank(tank):
    radius = tank["diameter"] / 2
    volume = math.pi * (radius ** 2) * tank["tank_length"]
    return volume

def partial_volume_of_tank(tank):
    radius = tank["diameter"] / 2
    height = tank["fill_level"]
    length = tank["tank_length"]

    if height < 0 or height > tank["diameter"]:
        print("Fehler: Ungültige Füllhöhe.")
        return None

    part1 = radius ** 2 * math.acos((radius - height) / radius)

    part2 = (radius - height) * math.sqrt(2 * radius * height - height ** 2)

    area = part1 - part2

    volume = area * length

    return volume

while True:
    while True:
        tanklength = entry_float("Gebe die Länge des Tanks in Metern ein: ")
        if tanklength <= 0:
            print("Fehler: Die Länge des Tanks muss eine positive Zahl sein.")
        else:
            break
    while True:
        diameter = entry_float("Gebe den Durchmesser des Tanks in Metern ein: ")
        if diameter <= 0:
            print("Fehler: Der Durchmesser des Tanks muss eine positive Zahl sein.")
        else:
            break

    contents = entry_string("Gebe das Inhalt des Tanks ein (z.b. Heizöl): ")

    while True:
        fill_level = entry_float("Gebe die gemessene Füllhöhe in Metern ein: ")
        if fill_level < 0 or fill_level > diameter:
            print("Fehler: Die Füllhöhe darf den Durchmesser des Tanks nicht überschreiten.")
        else:
            break

    create_tank(tanklength, diameter, contents, fill_level)

    check_is_empty()

    print(f"Volumen des Tanks: {volume_of_tank(tank_data):.2f} m³")
    print(f"Teilvolumen des Tanks: {partial_volume_of_tank(tank_data):.2f} m³")

    while True:
        reload = input("Möchtest du noch einen Tank erstellen? (J/N) ").strip().lower()

        if reload == "j":
            break
        elif reload == "n":
            print("Ohh, wie schade :( \nmachs gut!")
            exit()
        else:
            print("Versuchs nochmal, tippe J für Ja oder N für Nein.")