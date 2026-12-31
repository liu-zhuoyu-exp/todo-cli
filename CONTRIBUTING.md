# 贡献指南

感谢你对 todo-cli 项目的关注！本项目欢迎通过 Issue 和 Pull Request 参与贡献。

## 提交 Issue

提交 Issue 前，请先搜索已有 Issue，避免重复提交。

### Bug 报告

请尽量提供以下信息：

1. 操作系统和 Python 版本；
2. 复现步骤；
3. 预期结果；
4. 实际结果；
5. 相关命令和报错信息。

### 功能建议

请说明：

1. 希望解决的问题；
2. 期望的使用方式；
3. 可能的实现思路；
4. 是否愿意参与实现。

## 提交 Pull Request

提交 Pull Request 前，应先确认 Issue 或功能需求，从 main 分支创建独立功能分支，保持代码结构清晰，并补充必要的测试用例和文档说明。

### 主要贡献流程

1. 在 GitHub 中查看现有 Issue，或创建新的 Issue 说明问题、需求和改进建议；
2. Fork 项目仓库，并将自己的 Fork 克隆到本地；
3. 从 main 分支创建新的功能分支，例如 `feature/search-task`；
4. 修改代码、补充测试用例并更新 `README.md`；
5. 运行单元测试，确认测试全部通过；
6. 使用规范的提交信息提交代码，例如 `feat: add task search command`；
7. 将分支推送到自己的 Fork；
8. 在 GitHub 上创建 Pull Request，说明修改内容、测试结果和关联 Issue；
9. 根据维护者的审查意见进行修改，合并后删除已完成的功能分支。

### 测试要求

提交代码前请运行以下命令：

```bash
python test_todo.py
