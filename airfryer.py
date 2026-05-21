  os.system("clear")
def run_timer(food_item, actual_time, goal_time):
    time_elapsed = 0
    status = "undercooked"

    while time_elapsed <= actual_time:
        if time_elapsed < goal_time:
            status = "undercooked"
        elif time_elapsed == goal_time:
            status = "perfectly fried"
        else:
            status = "burned"
        clear()
        print(f"Time: {time_elapsed}s / Goal: {goal_time}s / Status: {status}")

        if status == "burned":
            print("Your food is burning! Taking out the food!")
            break

        time_elapsed += 1
        time.sleep(1)

    print(f"\nYour {food_item} is {status}!")

def main():
    recomend = [["fries", 15], ["chicken",18], ["steak",20], ["veggies",12]]

    print("--- Airfryer Menu ---")
    for i in range(len(recomend)):
        print(f"{i+1}. {recomend[i][0]} (Goal: {recomend[i][1]}s)")

    valid_choice = False
    food = ""

    while not valid_choice:
        try:
            choice = int(input(f"\nSelect the food you are cooking (1-{len(recomend)}): "))
            if 1 <= choice <= len(recomend):
                food = recomend[choice-1][0]
                goal=recomend[choice-1][1]
                actual = int(input(f"How many seconds do you want to cook the {food}? "))
                valid_choice = True
            else:
                print("Invalid selection. Please choose a number from the menu.")
        except ValueError:
            print("Please enter a valid number of seconds")


    run_timer(food, actual, goal)

if __name__ == "__main__":
    main()
