print("----- Home Control Panel -----")

lights_on = False
heating_on = False

time_of_day = input("Is it night? (yes/no): ").strip().lower()
temp_raw = input("Current temperature: ").strip()

if temp_raw.isdigit() or (temp_raw.startswith("-") and temp_raw[1:].isdigit()):
    temperature = int(temp_raw)
else:
    print("Invalid temperature. Using 20°C.")
    temperature = 20

option = ""

while option != "4":
    print("""
--- MENU ---
1) Turn on lights
2) Turn on heating
3) Show system status
4) Exit
""")

    option = input("Choose: ").strip()

    if option == "1":
        if lights_on:
            print("Lights are already on.")
        else:
            if time_of_day == "yes":
                lights_on = True
                print("Lights turned on.")
            else:
                print("Only possible to turn on the lights at night.")

    elif option == "2":
        if heating_on:
            print("Heating is already on.")
        else:
            if temperature < 18 and lights_on:
                heating_on = True
                print("Heating turned on.")
            elif temperature >= 18:
                print("Temperature must be below 18°C.")
            else:
                print("Turn on the lights first.")

    elif option == "3":
        print(f"""
--- STATUS ---
Lights:   {'ON' if lights_on else 'OFF'}
Heating:  {'ON' if heating_on else 'OFF'}
Temp:     {temperature}°C
Night:    {'YES' if time_of_day == 'yes' else 'NO'}
""")

    elif option == "4":
        print("Closing system...")

    else:
        print("Invalid option.")
