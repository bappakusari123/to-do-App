import function
import time
time = time.strftime("%b %d,%Y %H:%M:%S")
print(f"Today is {time}")

while True:
    user_input = input("Enter add show edit  delete or exit : ").lower()
    user_input = user_input.strip()

    if user_input.startswith("add"):
        add_input = user_input[4:]+"\n"

        todos = function.get_todos()

        add_input = add_input.capitalize()

        todos.append(add_input)
        function.write_todos(todos)

    elif  user_input.startswith("show"):

        todos = function.get_todos()

        for index, item in enumerate(todos):
            item = item.strip("\n")
            print(f"{index +1}.{item}")
    elif  user_input.startswith("edit"):
        try:
            edit_input = int(user_input[5:])

            todos = function.get_todos()

            print(todos[edit_input-1])

            edit_input1 = input("Enter new word : ").capitalize()+"\n"
            todos[edit_input-1] = edit_input1

            function.write_todos(todos)
        except ValueError:
            print("You enter wrong input!!!")
        except IndexError:
            print("You enter wrong number!!!")
            continue

    elif  user_input.startswith("delete"):
        try:

            todos = function.get_todos()

            input_delete= int(user_input[7:])


            todos.pop(input_delete-1)

            function.write_todos(todos)
        except IndexError:
            print("You enter wrong number!!!")
            continue

    elif  user_input.startswith("exit"):
        break
    else :
        print("You enter wrong input!!!")

print("Buy!!!!")






















