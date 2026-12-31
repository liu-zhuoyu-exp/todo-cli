import json
import os
import tempfile
import unittest
from unittest.mock import patch

import todo


class TodoTest(unittest.TestCase):
    def setUp(self):
        """每个测试用例使用独立的临时数据文件。"""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = os.path.join(self.temp_dir.name, "tasks.json")

        patcher = patch.object(todo, "DATA_FILE", self.data_file)
        patcher.start()
        self.addCleanup(patcher.stop)

        todo.ensure_data_file()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_task(self):
        todo.add_task("编写README")
        tasks = todo.load_tasks()

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["content"], "编写README")
        self.assertEqual(tasks[0]["status"], "todo")
        self.assertEqual(tasks[0]["id"], 1)

    def test_add_empty_task(self):
        todo.add_task("   ")
        tasks = todo.load_tasks()

        self.assertEqual(len(tasks), 0)

    def test_next_id_increases(self):
        todo.add_task("任务一")
        todo.add_task("任务二")
        tasks = todo.load_tasks()

        self.assertEqual(tasks[0]["id"], 1)
        self.assertEqual(tasks[1]["id"], 2)

    def test_done_task(self):
        todo.add_task("完成测试")
        todo.done_task(1)
        tasks = todo.load_tasks()

        self.assertEqual(tasks[0]["status"], "done")

    def test_done_nonexistent_task(self):
        todo.add_task("保留任务")
        todo.done_task(999)
        tasks = todo.load_tasks()

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["status"], "todo")

    def test_delete_task(self):
        todo.add_task("待删除任务")
        todo.delete_task(1)
        tasks = todo.load_tasks()

        self.assertEqual(len(tasks), 0)

    def test_delete_nonexistent_task(self):
        todo.add_task("保留任务")
        todo.delete_task(999)
        tasks = todo.load_tasks()

        self.assertEqual(len(tasks), 1)

    def test_filter_by_status(self):
        todo.add_task("待办任务")
        todo.done_task(1)

        all_tasks = todo.load_tasks()
        done_tasks = [task for task in all_tasks if task["status"] == "done"]
        todo_tasks = [task for task in all_tasks if task["status"] == "todo"]

        self.assertEqual(len(done_tasks), 1)
        self.assertEqual(len(todo_tasks), 0)

    def test_data_persisted(self):
        todo.add_task("持久化测试")

        with open(self.data_file, "r", encoding="utf-8") as f:
            saved_tasks = json.load(f)

        self.assertEqual(saved_tasks[0]["content"], "持久化测试")


if __name__ == "__main__":
    unittest.main()
