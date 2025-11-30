import sys

TODO_FILE = "todo.txt"

def read_todos():
    try:
        with open(TODO_FILE, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []

def write_todos(todos):
    with open(TODO_FILE, "w") as f:
        for item in todos:
            f.write(item + "\n")

def add(task):
    todos = read_todos()
    todos.append(task)
    write_todos(todos)
    print(f"添加成功：{task}")

def show():
    todos = read_todos()
    if not todos:
        print("暂无待办事项")
        return
    print("你的待办事项：")
    for i, t in enumerate(todos, 1):
        print(f"{i}. {t}")

def delete(index):
    todos = read_todos()
    try:
        removed = todos.pop(index - 1)
        write_todos(todos)
        print(f"删除成功：{removed}")
    except:
        print("无效的编号")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python todo.py [add/show/delete] [参数]")
    elif sys.argv[1] == "add":
        add(" ".join(sys.argv[2:]))
    elif sys.argv[1] == "show":
        show()
    elif sys.argv[1] == "delete":
        delete(int(sys.argv[2]))
    else:
        print("未知命令")


