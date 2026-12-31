# todo-cli

一个基于 Python 标准库实现的命令行待办事项管理工具，支持新增、查看、完成、删除和按状态筛选任务。任务数据以 JSON 文件保存在本地，无需安装第三方依赖。

## 功能特性

- 新增任务
- 查看全部任务
- 按待办、已完成状态筛选任务
- 将任务标记为已完成
- 删除指定任务
- 自动创建本地数据文件
- 提供单元测试

## 运行环境

- Python 3.8 及以上版本
- Windows、macOS 或 Linux
- 无需安装第三方依赖

## 安装与运行

- 运行命令：
- python todo.py add "完成开源实践报告"
- python todo.py list
- python todo.py list --status todo
- python todo.py list --status done
- python todo.py done 1
- python todo.py delete 1
- 运行单元测试：
- python test_todo.py
  
克隆仓库：

```bash
git clone https://github.com/liu-zhuoyu-exp/todo-cli.git
cd todo-cli
