import json
import os

# 数据文件名称
DATA_FILE = "tasks.json"
tasks = []

# 加载保存的任务
def load_tasks():
    global tasks
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            tasks = json.load(f)
        print(f"已加载 {len(tasks)} 个任务")
    else:
        print("首次使用，没有历史任务")

# 保存任务到文件
def save_tasks():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def show_menu():
    print("\n=== 王英舒的待办清单 V2.0 ===")
    print(f"当前任务数: {len(tasks)}")
    print("1. 添加任务")
    print("2. 查看任务")
    print("3. 删除任务")
    print("4. 保存并退出")

def add_task():
    task = input("请输入任务: ")
    if task.strip():
        tasks.append(task)
        print(f"已添加: {task}")
        save_tasks()
    else:
        print("任务不能为空")

def show_tasks():
    if not tasks:
        print("暂无任务")
        return
    print("\n=== 任务列表 ===")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

def delete_task():
    show_tasks()
    if not tasks:
        return
    try:
        num = int(input("请输入要删除的任务编号: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num-1)
            print(f"已删除: {removed}")
            save_tasks()
        else:
            print("编号无效")
    except ValueError:
        print("请输入数字")

load_tasks()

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
        save_tasks()
        print("任务已保存，再见！")
        break
    else:
        print("无效选择，请输入1-4")
