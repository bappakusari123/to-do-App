def get_todos(filepath="todo.txt"):
    with open(filepath, "r") as file_local:
        todos_local = file_local.readlines()
    return todos_local

def write_todos(todos_local,filepath="todo.txt"):
    with open("todo.txt", "w") as file_local:
        file_local.writelines(todos_local)

if __name__ =="__main__":
    print("bappa")