
from pathlib import Path
import requests
from task_manager import show_tasks, get_task_statistics, search_task_title, search_task_userid, save_tasks_to_json

try:
    response = requests.get("https://jsonplaceholder.typicode.com/todos", timeout=10) #get zahtev sa kojim uzimam podatke sa datog linka
    response.raise_for_status() #proverava HTTP status odgovora

except requests.exceptions.ConnectionError: #error handeling
    print("Connection Error")

except requests.exceptions.Timeout:
    print("Request Timed out")

except requests.exceptions.HTTPError as error:
    print(f"HTTP Error {error}")

except requests.exceptions.RequestException as error:
    print(f"Request Exception {error}")

else:   #ovaj else se izvrsava samo ako je try blok uspeo bez ikakvih errora
    data = response.json()
    total, completed, uncompleted, rate = get_task_statistics(data)

    output_dir = Path(__file__).parent / "output"

    is_running = True

    while is_running:

        print("Show completed tasks (1)")       #meni sa opcijama
        print("Show uncompleted tasks (2)")
        print("Show every task (3)")
        print("Search task by title (4)")
        print("Search task by user ID (5)")
        print("Task statistics (6)")
        print("Dump all tasks into a JSON file (7)")
        print("Dump statistics into a JSON file (8)")
        print("Exit (0)")
        choice = input("\nEnter a number: ")
        print()

        results = {     #"ispis" rezultata
            "Total tasks:": total,
            "Completed tasks:": completed,
            "Uncompleted tasks:": uncompleted,
            "Completion rate:": rate
        }

        try:    #error handeling
            choice = int(choice)
            if choice not in [0,1,2,3,4,5,6,7,8]:
                print("Invalid choice\n")
                continue

        except ValueError:
            print("You need to enter a number\n")
            continue

        if choice == 0:
            is_running = False
            break

        for task in data:

            if choice == 1:
                if task['completed']:
                    show_tasks(task)

            elif choice == 2:
                if not task['completed']:
                    show_tasks(task)

            elif choice == 3:
                show_tasks(task)

        if choice == 4:
            search_term = input("Enter a search term (exit): ").lower()

            if search_term == "exit":
                break

            result = search_task_title(data,search_term)

            if result:
                for task in result:
                    show_tasks(task)

            else:
                print("\nNo task found\n")

        elif choice == 5:
            id_search = input("Enter an id (exit - 0): ")

            try:
                id_search = int(id_search)
            except ValueError:
                print("You need to enter a number\n")

            if id_search == 0:
                break

            result = search_task_userid(data,id_search)

            if result:
                for task in result:
                    show_tasks(task)
            else:
                print("\nNo task found\n")

        elif choice == 6:
            print(results) #line 41-43

        elif choice == 7:
            file_path = output_dir / "all_tasks.json"

            save_tasks_to_json(data, file_path)

        elif choice == 8:
            file_path = output_dir / "statistics.json"

            save_tasks_to_json(results, file_path)