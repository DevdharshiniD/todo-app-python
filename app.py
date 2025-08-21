from tasks import TaskManager
from utils import print_header

def main():
    print_header("Simple To-Do App")

    manager = TaskManager()

    manager.add_task("Buy groceries")
    manager.add_task("Read a book")

    print("Your tasks:")
    print("All your tasks:")
    for t in manager.list_tasks():
        print("-", t)

if __name__ == "__main__":
    main()
