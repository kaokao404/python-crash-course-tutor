# VS Code 练习配置片段

> 这些是可选配置。如果用户希望 Skill 帮其设置 VS Code，可复制相应片段到用户工作区的 `.vscode/tasks.json` 或 `settings.json`。
> Skill 不会自动覆盖用户配置，只会在用户要求时提供。

## 推荐的文件夹结构

本 Skill 默认使用的工作区（示例路径，请替换为你自己的目录）：

```
<YOUR_WORKSPACE_DIR>\
├── .tutor\
│   ├── 00-学习计划.md
│   ├── 进度追踪.md
│   └── 学习日志-YYYY-MM-DD.md
├── ch01_starting/
│   └── hello.py
├── ch02_variables/
│   └── message.py
├── ch03_lists/
│   └── guests.py
├── ...
└── .vscode/
    └── tasks.json
```

## tasks.json：运行当前 Python 文件

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Run Python file",
      "type": "shell",
      "command": "python",
      "args": ["${file}"],
      "group": {
        "kind": "build",
        "isDefault": true
      },
      "presentation": {
        "echo": true,
        "reveal": "always",
        "focus": false,
        "panel": "shared"
      },
      "problemMatcher": []
    }
  ]
}
```

绑定快捷键后，按 `Ctrl+Shift+B`（Windows）即可运行当前文件。

## settings.json：推荐设置

```json
{
  "python.terminal.activateEnvironment": false,
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "ms-python.autopep8",
  "files.autoSave": "afterDelay"
}
```

## 终端运行命令

如果用户不想配置 tasks.json，可直接在 VS Code 终端中运行：

```bash
python ch02_message.py
```

或在 Windows PowerShell 中：

```powershell
py ch02_message.py
```

## 调试小贴士

- 在代码左侧行号旁单击设置断点。
- 按 `F5` 启动调试，可逐行查看变量值。
- 遇到错误时，把终端中的完整报错复制到侧边栏发给 Skill。
