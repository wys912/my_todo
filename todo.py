tasks = []

def show_menu():
    print("\n=== 王英舒的待办清单 ===")
    print("1. 添加任务")
    print("2. 查看任务")
    print("3. 删除任务")
    print("4. 退出")

def add_task():
    task = input("请输入任务: ")
    tasks.append(task)
    print(f"已添加: {task}")

def show_tasks():
    if not tasks:
        print("暂无任务")
        return
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

def delete_task():
    show_tasks()
    num = input("请输入要删除的任务编号: ")
    if num.isdigit():
        num = int(num)
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num-1)
            print(f"已删除: {removed}")
        else:
            print("编号无效")
    else:
        print("请输入数字")

while True:
    show_menu()
    choice = input("请选择: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("再见！")
        break
    else:
        print("无效选择")
