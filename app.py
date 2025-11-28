def main():
    print("Welcome to my Python program!")

    hours_str = input("How many hours did you study today? ")

    try:
        hours = float(hours_str)
    except ValueError:
        print("Please enter a valid number such as 2 or 2.5.")
        return

    weekly_hours = hours * 7
    print(f"You will study about {weekly_hours:.1f} hours this week.")

if __name__ == "__main__":
    main()
