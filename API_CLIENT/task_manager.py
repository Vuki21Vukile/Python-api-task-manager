
import json
from pathlib import Path

def show_tasks(task):
    print(f"ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Completed: {task['completed']}")
    print("-" * 30)

def get_task_statistics(data):

    total = len(data)
    total_completed = 0
    total_uncompleted = 0

    for task in data:
        if task['completed']:
            total_completed += 1
        else:
            total_uncompleted += 1

    completion_rate = total_completed / total * 100

    results = (total, total_completed, total_uncompleted, completion_rate)
    return results

def search_task_title(data, search_term):
    results = []

    for task in data:
        if search_term in task['title'].lower():
            results.append(task)

    return results

def search_task_userid(data, id_search):
    results = []

    for task in data:
        if task['userId'] == id_search:
            results.append(task)

    return results

def save_tasks_to_json(data, filename):

    Path(filename).parent.mkdir(parents=True, exist_ok=True)

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)