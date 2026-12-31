import argparse
import json
import os
from datetime import datetime


DATA_DIR = os.path.join(os.path.expanduser("~"), ".todo-cli")
DATA_FILE = os.path.join(DATA_DIR, "tasks.json")


def ensure_data_file():
    """确保数据目录和数据文件存在。"""
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=2)


def load_tasks():
    """读取任务列表。"""
    ensure_data_file()
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks):
    """保存任务列表。"""
    ensure_data_file()
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def next_id(tasks):
    """生成下一个任务编号。"""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def add_task(content):
    """新增任务。"""
    if not content.strip():
        print("任务内容不能为空。")
        return

    tasks = load_tasks()
    task = {
        "id": next_id(tasks),
        "content": content.strip(),
        "status": "todo",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"已添加任务：{task['content']}（编号：{task['id']}）")


def list_tasks(status=None):
    """查看任务列表。"""
    tasks = load_tasks()

    if status:
        tasks = [task for task in tasks if task["status"] == status]

    if not tasks:
        print("暂无符合条件的任务。")
        return

    print(f"{'编号':<6}{'状态':<8}{'创建时间':<22}任务内容")
    print("-" * 60)
    for task in tasks:
        status_text = "待办" if task["status"] == "todo" else "已完成"
        print(
            f"{task['id']:<6}{status_text:<8}"
            f"{task['created_at']:<22}{task['content']}"
        )


def done_task(task_id):
    """将指定任务标记为完成。"""
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "done"
            save_tasks(tasks)
            print(f"任务 {task_id} 已标记为完成。")
            return

    print(f"未找到编号为 {task_id} 的任务。")


def delete_task(task_id):
    """删除指定任务。"""
    tasks = load_tasks()

    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted = tasks.pop(index)
            save_tasks(tasks)
            print(f"已删除任务 {task_id}：{deleted['content']}")
            return

    print(f"未找到编号为 {task_id} 的任务。")


def main():
    parser = argparse.ArgumentParser(description="命令行待办事项管理工具")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="新增任务")
    add_parser.add_argument("content", help="任务内容")

    list_parser = subparsers.add_parser("list", help="查看任务")
    list_parser.add_argument(
        "--status",
        choices=["todo", "done"],
        help="按状态筛选：todo 表示待办，done 表示已完成",
    )

    done_parser = subparsers.add_parser("done", help="标记任务完成")
    done_parser.add_argument("id", type=int, help="任务编号")

    delete_parser = subparsers.add_parser("delete", help="删除任务")
    delete_parser.add_argument("id", type=int, help="任务编号")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.content)
    elif args.command == "list":
        list_tasks(args.status)
    elif args.command == "done":
        done_task(args.id)
    elif args.command == "delete":
        delete_task(args.id)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
