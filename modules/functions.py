FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    """Read a text file and return the list of to-do items without newlines."""
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return [todo.strip() for todo in todos_local]  # remove \n


def write_todos(todos_arg, filepath=FILEPATH):
    """Write the to-do items list in the text file, each on a new line."""
    with open(filepath, "w") as file_local:
        file_local.writelines(todo + "\n" for todo in todos_arg)


if __name__ == "__main__":
    print("Hello from functions.py")
