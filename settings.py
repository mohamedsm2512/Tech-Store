setting = {
    "store_name": "tech store",
    "currency": "EGP",
    "theme": "light",
    "discount_threshold": 100,
    "discount_rate": 0.10,
}

allowed_values = {
    "currency": ["EGP", "USD", "EUR"],
    "theme": ["light", "dark"],
}


def settings_menu(settings: dict) -> None:
    while True:
        print("\n===== SETTINGS MENU =====")
        print("1. View Settings")
        print("2. Update Store Name")
        print("3. Update Currency")
        print("4. Update Theme")
        print("5. Update Discount Threshold")
        print("6. Update Discount Rate")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            print_setting(settings)

        elif choice == "2":
            name = input("Enter store name: ")

            if name.strip():
                update_setting(settings, store_name=name.strip())
            else:
                print("Store name cannot be empty!")

        elif choice == "3":
            currency = input("Enter currency (EGP/USD/EUR): ").upper()
            update_setting(settings, currency=currency)

        elif choice == "4":
            theme = input("Enter theme (light/dark): ").lower()
            update_setting(settings, theme=theme)

        elif choice == "5":
            try:
                threshold = float(input("Enter discount threshold: "))
                update_setting(settings, discount_threshold=threshold)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "6":
            try:
                rate = float(input("Enter discount rate (0 to 1): "))
                update_setting(settings, discount_rate=rate)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "0":
            break

        else:
            print("Invalid choice!")


def print_setting(settings: dict) -> None:
    print("\n===== STORE SETTINGS =====")

    for key, value in settings.items():
        print(f"{key}: {value}")


def update_setting(settings: dict, **kwargs) -> None:
    updated = False

    for key, value in kwargs.items():

        if key in allowed_values:
            if value not in allowed_values[key]:
                print(f"Invalid value for {key}!")
                continue

        if key == "discount_threshold":
            if not isinstance(value, (int, float)) or value < 0:
                print("Discount threshold must be a positive number!")
                continue

        if key == "discount_rate":
            if not isinstance(value, (int, float)) or not 0 <= value <= 1:
                print("Discount rate must be between 0 and 1!")
                continue

        settings[key] = value
        updated = True

    if updated:
        print("Settings updated successfully!")
