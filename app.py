# app.py
# Simple user program for the Git + VSCode assignment
# Tasks completed:
# 1) Welcome message
# 2) User input
# 3) Calculation
# 4) Formatted output
# 5) Basic error handling
# 6) Comments + final touches

def main():
    print("Welcome to my Python program!")  # Task 1

    # Task 2 - ask the user for input
    hours_str = input("How many hours did you study today? ")

    # Task 5 - error handling
    try:
        hours = float(hours_str)
    except ValueError:
        print("Please enter a valid number (like 2 or 2.5). Program will exit.")
        return

    # Task 3 - calculation
    weekly_hours = hours * 7
    print(f"You are on track to study {weekly_hours:.1f} hours this week.")

    # Task 4 - formatted output
    print(f"You are on track to study {weekly_hours:.1f} hours this week based on {hours:.2f} hours today.")

    # Extra messages (optional)
    if weekly_hours >= 35:
        print("Great job — you're studying a lot! Keep balance in mind.")
    elif weekly_hours >= 14:
        print("Good progress — steady studying pays off.")
    else:
        print("Consider increasing study time to meet your goals.")

if __name__ == "__main__":
    main()
