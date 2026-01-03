def add_energy_usage(usages):
    try:
        value = float(input("Enter energy usage in kWh: "))
        usages.append(value)
        print("Usage added successfully.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def show_summary(usages):
    if not usages:
        print("No energy usage recorded yet.\n")
        return

    total = sum(usages)
    average = total / len(usages)

    print("\n--- Energy Consumption Summary ---")
    print(f"Days Recorded: {len(usages)}")
    print(f"Total Consumption: {total:.2f} kWh")
    print(f"Average Daily Usage: {average:.2f} kWh")

    if average > 30:
        print("⚠️ High consumption detected. Consider energy-saving measures.\n")
    else:
        print("✅ Energy usage is within a healthy range.\n")


def main():
    usages = []

    while True:
        print("Energy Consumption Tracker")
        print("1. Add daily energy usage")
        print("2. View summary")
        print("3. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_energy_usage(usages)
        elif choice == "2":
            show_summary(usages)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.\n")


if __name__ == "__main__":
    main()
